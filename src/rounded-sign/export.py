#!/usr/bin/env python3
"""Export separate material volumes as a single multipart 3MF assembly."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile


CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
ET.register_namespace("", CORE)


def tag(name):
    return f"{{{CORE}}}{name}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--openscad", help="OpenSCAD executable or AppImage path")
    parser.add_argument("-D", dest="defines", action="append", default=[],
                        help="OpenSCAD parameter override (repeatable)")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    executable = args.openscad or shutil.which("openscad")
    if executable is None:
        images = sorted(root.glob("OpenSCAD*.AppImage"))
        if len(images) != 1:
            parser.error("Pass --openscad with the path to an OpenSCAD executable")
        executable = str(images[0])
    elif Path(executable).exists():
        executable = str(Path(executable).resolve())

    output = Path(__file__).resolve().parent
    env = dict(os.environ)
    env.setdefault("QT_QPA_PLATFORM", "offscreen")
    env.setdefault("APPIMAGE_EXTRACT_AND_RUN", "1")
    model = ET.Element(tag("model"), {"unit": "millimeter", "xml:lang": "en-US"})
    resources = ET.SubElement(model, tag("resources"))
    materials = ET.SubElement(resources, tag("basematerials"), {"id": "1"})
    for name, color in [("Black base", "#000000FF"), ("White lettering", "#FFFFFFFF")]:
        ET.SubElement(materials, tag("base"), {"name": name, "displaycolor": color})

    for index, (part, name) in enumerate([("base", "Black base"), ("text", "White lettering")]):
        part_file = output / f"{part}.3mf"
        command = [executable, "--hardwarnings"]
        for define in args.defines:
            command.extend(["-D", define])
        command.extend(["-D", f'part="{part}"', "-o", str(part_file),
                        "-o", str(output / f"{part}.stl"),
                        str(output / "rounded-sign.scad")])
        subprocess.run(command, env=env, check=True)
        with zipfile.ZipFile(part_file) as archive:
            source = ET.fromstring(archive.read("3D/3dmodel.model"))
        meshes = source.findall(f".//{tag('mesh')}")
        if len(meshes) != 1:
            raise ValueError(f"Expected one mesh for {part}, got {len(meshes)}")
        mesh = meshes[0]
        # Material IDs from the intermediate file belong to a different resource table.
        for triangle in mesh.iter(tag("triangle")):
            for key in ("pid", "p1", "p2", "p3"):
                triangle.attrib.pop(key, None)
        obj = ET.SubElement(resources, tag("object"), {
            "id": str(index + 2), "type": "model", "name": name,
            "pid": "1", "pindex": str(index),
        })
        obj.append(mesh)

    assembly = ET.SubElement(resources, tag("object"), {
        "id": "4", "type": "model", "name": "Rounded sign",
    })
    components = ET.SubElement(assembly, tag("components"))
    for object_id in ("2", "3"):
        ET.SubElement(components, tag("component"), {"objectid": object_id})
    build = ET.SubElement(model, tag("build"))
    ET.SubElement(build, tag("item"), {"objectid": "4"})

    destination = output / "sign.3mf"
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", '''<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>''')
        archive.writestr("_rels/.rels", '''<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rel0" Target="/3D/3dmodel.model" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>''')
        archive.writestr("3D/3dmodel.model", ET.tostring(model, encoding="utf-8", xml_declaration=True))
    print(f"Exported {destination} with separate black base and white lettering volumes")


if __name__ == "__main__":
    main()
