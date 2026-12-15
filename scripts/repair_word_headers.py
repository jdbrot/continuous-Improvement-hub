#!/usr/bin/env python3
"""Apply reviewed header flags and a title to a copy of a Google-exported DOCX.

This deliberately requires explicit, one-based table numbers. It does not infer
headers from table shape or modify the working Google Doc. The supported input
has unnested w:tbl elements, existing w:tblHeader/w:tblLook properties, and no
core-properties part. Other package parts and document XML bytes are preserved.
Render and inspect the output before publishing; flags alone are not an
accessibility-conformance test.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}
CORE_REL = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties"
CORE_TYPE = "application/vnd.openxmlformats-package.core-properties+xml"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def replace_attribute(tag, name, value):
    pattern = re.compile(rb"\b" + name + rb'="[^"]*"')
    replacement = name + b'="' + value + b'"'
    if pattern.search(tag):
        return pattern.sub(lambda _: replacement, tag, count=1)
    if not tag.endswith(b"/>"):
        raise ValueError("Expected a self-closing property element")
    return tag[:-2] + b" " + replacement + b"/>"


def repair(source, output, title, header_tables, link_from=None, link_to=None):
    source, output = Path(source), Path(output)
    if source.resolve() == output.resolve():
        raise ValueError("Use a different output path to preserve the source")
    if output.exists():
        raise FileExistsError(output)
    if bool(link_from) != bool(link_to):
        raise ValueError("Both link_from and link_to are required for a link change")
    selected = set(header_tables)
    if not selected or len(selected) != len(header_tables):
        raise ValueError("Provide distinct, reviewed table numbers")
    with ZipFile(source) as package:
        infos = package.infolist()
        parts = {info.filename: package.read(info.filename) for info in infos}
        archive_comment = package.comment
    if "docProps/core.xml" in parts:
        raise ValueError("This focused repair expects no existing core-properties part")
    before = dict(parts)
    document = parts["word/document.xml"]
    tree = ET.fromstring(document)
    tables = tree.findall(".//w:tbl", NS)
    if any(t.find(".//w:tbl", NS) is not None for t in tables):
        raise ValueError("Nested tables require a separate, reviewed edit")
    spans = list(re.finditer(rb"<w:tbl(?:\s[^>]*)?>.*?</w:tbl>", document, re.S))
    if len(spans) != len(tables) or not selected.issubset(range(1, len(tables) + 1)):
        raise ValueError("Table indexing did not match the reviewed selection")
    replacements = []
    headers = []
    for number in sorted(selected):
        table = tables[number - 1]
        row = table.find("w:tr", NS)
        cells = row.findall("w:tc", NS) if row is not None else []
        if len(cells) < 2:
            raise ValueError(f"Table {number} is an entry area, not a multicolumn data table")
        span = spans[number - 1]
        block = span.group()
        row_match = re.search(rb"<w:tr(?:\s[^>]*)?>.*?</w:tr>", block, re.S)
        header_match = re.search(rb"<w:tblHeader\b[^>]*/>", row_match.group())
        look_match = re.search(rb"<w:tblLook\b[^>]*/>", block[:row_match.start()])
        if header_match is None or look_match is None:
            raise ValueError(f"Table {number} lacks the expected exported properties")
        header_before = header_match.group()
        header_after = replace_attribute(header_before, b"w:val", b"1")
        look_before = look_match.group()
        old_val = re.search(rb'\bw:val="([0-9A-Fa-f]+)"', look_before)
        if old_val is None:
            raise ValueError(f"Table {number} lacks the expected tblLook bitmask")
        new_val = f"{int(old_val.group(1), 16) | 0x0020:04X}".encode()
        look_after = replace_attribute(look_before, b"w:val", new_val)
        look_after = replace_attribute(look_after, b"w:firstRow", b"1")
        start = row_match.start() + header_match.start()
        end = row_match.start() + header_match.end()
        changed = block[:start] + header_after + block[end:]
        changed = changed[:look_match.start()] + look_after + changed[look_match.end():]
        replacements.append((span.start(), span.end(), changed))
        headers.append({
            "table": number,
            "columns": len(cells),
            "header_labels": ["".join(c.itertext()) for c in cells],
            "tblHeader": True,
            "tblLook_firstRow": True,
        })
    for start, end, changed in reversed(replacements):
        document = document[:start] + changed + document[end:]
    ET.fromstring(document)
    parts["word/document.xml"] = document

    root_rels = parts["_rels/.rels"]
    if CORE_REL.encode() in root_rels or b'Id="rIdCoreProperties"' in root_rels:
        raise ValueError("Unexpected existing core-properties relationship")
    relation = (f'<Relationship Id="rIdCoreProperties" Type="{CORE_REL}" '
                'Target="docProps/core.xml"/>').encode()
    if root_rels.count(b"</Relationships>") != 1:
        raise ValueError("Unexpected root relationship XML")
    parts["_rels/.rels"] = root_rels.replace(b"</Relationships>", relation + b"</Relationships>")
    content_types = parts["[Content_Types].xml"]
    if b'PartName="/docProps/core.xml"' in content_types or content_types.count(b"</Types>") != 1:
        raise ValueError("Unexpected core-properties content type")
    override = f'<Override PartName="/docProps/core.xml" ContentType="{CORE_TYPE}"/>'.encode()
    parts["[Content_Types].xml"] = content_types.replace(b"</Types>", override + b"</Types>")
    parts["docProps/core.xml"] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:title>{escape(title)}</dc:title></cp:coreProperties>\n'
    ).encode()
    links = []
    if link_from:
        part_name = "word/_rels/document.xml.rels"
        if parts[part_name].count(link_from.encode()) != 1:
            raise ValueError("Expected exactly one matching template relationship")
        parts[part_name] = parts[part_name].replace(link_from.encode(), link_to.encode())
        links.append({"part": part_name, "from": link_from, "to": link_to})
    for name, data in parts.items():
        if name.endswith((".xml", ".rels")):
            ET.fromstring(data)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w") as package:
        package.comment = archive_comment
        for info in infos:
            package.writestr(info, parts[info.filename])
        info = ZipInfo("docProps/core.xml", date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        package.writestr(info, parts["docProps/core.xml"])
    with ZipFile(output) as package:
        if package.testzip() is not None:
            raise ValueError("Output package integrity check failed")
        for name, data in parts.items():
            if package.read(name) != data:
                raise ValueError(f"Output part differs from the intended bytes: {name}")
    return {
        "file": output.name,
        "source_sha256": sha256(source.read_bytes()),
        "sha256": sha256(output.read_bytes()),
        "bytes": output.stat().st_size,
        "core_title": title,
        "header_rows": headers,
        "unchanged_entry_tables": [i for i in range(1, len(tables) + 1) if i not in selected],
        "changed_parts": [n for n in before if before[n] != parts[n]],
        "added_parts": ["docProps/core.xml"],
        "hyperlink_adjustments": links,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--header-tables", nargs="+", type=int, required=True)
    parser.add_argument("--link-from")
    parser.add_argument("--link-to")
    args = parser.parse_args()
    print(json.dumps(repair(args.source, args.output, args.title, args.header_tables,
                            args.link_from, args.link_to), indent=2))


if __name__ == "__main__":
    main()
