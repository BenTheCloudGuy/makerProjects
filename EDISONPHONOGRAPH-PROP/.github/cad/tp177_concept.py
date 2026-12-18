"""Purpose: generate provisional TP-177 concept parts. Tier: L1. Env: none.

Usage: execute with runpy in the established CAD venv; see the project README.
"""

import json
import sys
from pathlib import Path

import lib3mf
import numpy as np
import trimesh
from build123d import (
    Align, Box, Cylinder, Pos, RectangleRounded, Rot, extrude,
)
from PIL import Image, ImageColor

ROOT = Path(__file__).resolve().parents[2]
SHARED_CAD = ROOT.parent / ".github" / "cad"
sys.path.insert(0, str(SHARED_CAD))
from render_retro import draw, label

OUTPUT = ROOT / "models" / "concept-v1"
BLACK = "#292d32"
METAL = "#b3b7bc"
RECORD = "#735444"
LINEAR_TOLERANCE = 0.08
ANGULAR_TOLERANCE = 0.12

# These are concept parameters, not measurements of the operator's TP-177.
BED_LENGTH, BED_DEPTH = 300.0, 150.0
DECK_TOP = 17.0
SHAFT_Y, SHAFT_Z = -12.0, 64.0
GUIDE_Y, GUIDE_Z = 50.0, 70.0
RECORD_LENGTH, RECORD_OD, RECORD_ID = 100.0, 56.0, 46.0
CARRIAGE_X = 40.0
MIN_Z = (Align.CENTER, Align.CENTER, Align.MIN)
PARTS = {}


def box(x, y, z, center):
    return Pos(*center) * Box(x, y, z)


def cylinder_x(radius, length, start, y, z):
    return Pos(start, y, z) * Rot(Y=90) * Cylinder(
        radius, length, align=MIN_Z
    )


def tube_x(outer, inner, length, start, y, z):
    return cylinder_x(outer, length, start, y, z) - cylinder_x(
        inner, length + 2, start - 1, y, z
    )


def add_part(name, solid, color=BLACK, print_rotation=(0, 0, 0)):
    PARTS[name] = (solid, color, print_rotation)


def make_parts():
    bed = extrude(RectangleRounded(BED_LENGTH, BED_DEPTH, 7), amount=5)
    bed += Pos(0, 0, 5) * extrude(
        RectangleRounded(272, 126, 6), amount=7
    )
    bed += Pos(0, 0, 12) * extrude(
        RectangleRounded(254, 112, 5), amount=5
    )
    # Cosmetic recess, not a measured motor or belt opening.
    bed -= box(166, 69, 3, (-25, -12, 16.5))
    for x in (-140, 140):
        for y in (-65, 65):
            bed -= Pos(x, y, -1) * Cylinder(2.2, 8, align=MIN_Z)
    add_part("01-bedplate", bed)

    for side, x in (("left", -116), ("right", 116)):
        support = box(24, 42, 6, (x, SHAFT_Y, DECK_TOP + 3))
        support += box(14, 23, 40, (x, SHAFT_Y, DECK_TOP + 26))
        support += cylinder_x(12, 14, x - 7, SHAFT_Y, SHAFT_Z)
        support -= cylinder_x(4.3, 26, x - 13, SHAFT_Y, SHAFT_Z)
        add_part(f"02-spindle-support-{side}", support)

    for side, x in (("left", -120), ("right", 120)):
        support = box(22, 24, 5, (x, GUIDE_Y, DECK_TOP + 2.5))
        support += box(12, 14, 45, (x, GUIDE_Y, 44.5))
        support += cylinder_x(9, 12, x - 6, GUIDE_Y, GUIDE_Z)
        support -= cylinder_x(4.3, 24, x - 12, GUIDE_Y, GUIDE_Z)
        add_part(f"03-guide-support-{side}", support)

    mandrel = cylinder_x(4, 280, -140, SHAFT_Y, SHAFT_Z)
    mandrel += cylinder_x(22.7, 104, -93, SHAFT_Y, SHAFT_Z)
    mandrel += cylinder_x(29, 3, 11, SHAFT_Y, SHAFT_Z)
    add_part("04-mandrel-and-axle", mandrel, BLACK, (0, -90, 0))

    record = tube_x(
        RECORD_OD / 2, RECORD_ID / 2, RECORD_LENGTH,
        -90, SHAFT_Y, SHAFT_Z,
    )
    # Sparse decorative rings suggest grooves; these do not encode audio.
    for start in np.arange(-86, 7, 2):
        groove = tube_x(
            RECORD_OD / 2 + 0.5, RECORD_OD / 2 - 0.25,
            0.35, float(start), SHAFT_Y, SHAFT_Z,
        )
        record -= groove
    add_part("05-cylinder-record", record, RECORD, (0, -90, 0))

    guide = cylinder_x(4, 288, -144, GUIDE_Y, GUIDE_Z)
    add_part("06-guide-rail", guide, BLACK, (0, -90, 0))

    bridge = box(30, 86, 10, (CARRIAGE_X, 19, 90))
    bridge += box(28, 16, 20, (CARRIAGE_X, GUIDE_Y, 80))
    bridge += cylinder_x(
        12, 28, CARRIAGE_X - 14, GUIDE_Y, GUIDE_Z
    )
    bridge += Pos(CARRIAGE_X, SHAFT_Y, 95) * Cylinder(
        16, 26, align=MIN_Z
    )
    bridge -= cylinder_x(
        4.3, 34, CARRIAGE_X - 17, GUIDE_Y, GUIDE_Z
    )
    bridge -= Pos(CARRIAGE_X, SHAFT_Y, 84) * Cylinder(
        11.5, 39, align=MIN_Z
    )
    add_part("07-carriage-and-horn-socket", bridge, BLACK, (180, 0, 0))

    housing = tube_x(21, 17.5, 32, 24, SHAFT_Y, SHAFT_Z)
    add_part("08-reproducer-housing", housing, BLACK, (0, -90, 0))
    cap = tube_x(21, 4.3, 3, 21, SHAFT_Y, SHAFT_Z)
    cap += tube_x(19, 17.7, 2, 19, SHAFT_Y, SHAFT_Z)
    add_part("09-reproducer-face-ring", cap, METAL, (0, -90, 0))

    pulley = tube_x(20, 4.3, 7, -139, SHAFT_Y, SHAFT_Z)
    pulley += tube_x(23, 4.3, 1.5, -140.5, SHAFT_Y, SHAFT_Z)
    pulley += tube_x(23, 4.3, 1.5, -132, SHAFT_Y, SHAFT_Z)
    add_part("10-belt-pulley", pulley, BLACK, (0, -90, 0))


def mesh_of(solid):
    vertices, triangles = solid.tessellate(
        LINEAR_TOLERANCE, ANGULAR_TOLERANCE
    )
    return trimesh.Trimesh(
        vertices=[tuple(vertex) for vertex in vertices],
        faces=triangles, process=True,
    )


def print_transform(mesh, angles):
    transform = trimesh.transformations.euler_matrix(*np.radians(angles))
    oriented = mesh.copy()
    oriented.apply_transform(transform)
    translation = np.eye(4)
    translation[:3, 3] = [
        -oriented.bounds[:, 0].mean(),
        -oriented.bounds[:, 1].mean(),
        -oriented.bounds[0, 2],
    ]
    return translation @ transform


def preview(assembly, filename, title, elevation, azimuth):
    image = Image.new("RGB", (1600, 1100), "#edf0f2")
    image.paste(draw(list(assembly.values()), 1500, 860, elevation, azimuth),
                (50, 125))
    label(image, (800, 28), title, 26)
    label(image, (800, 1030),
          "PROVISIONAL CONCEPT | mm | no verified fit or functional drive", 20)
    image.save(OUTPUT / filename)
    print("Rendered", filename, flush=True)


def export_assembly(assembly, path):
    wrapper = lib3mf.get_wrapper()
    model = wrapper.CreateModel()
    model.SetUnit(lib3mf.ModelUnit.MilliMeter)
    materials = model.AddBaseMaterialGroup()
    group = model.AddComponentsObject()
    group.SetName("TP-177 upper mechanism | PROVISIONAL")
    identity = wrapper.GetIdentityTransform()
    for name, (mesh, color) in assembly.items():
        material = materials.AddMaterial(
            name, wrapper.RGBAToColor(*ImageColor.getrgb(color), 255)
        )
        vertices, triangles = [], []
        for coordinates in mesh.vertices:
            vertex = lib3mf.Position()
            vertex.Coordinates[:] = coordinates
            vertices.append(vertex)
        for indices in mesh.faces:
            triangle = lib3mf.Triangle()
            triangle.Indices[:] = indices
            triangles.append(triangle)
        obj = model.AddMeshObject()
        obj.SetName(name)
        obj.SetGeometry(vertices, triangles)
        obj.SetObjectLevelProperty(materials.GetResourceID(), material)
        group.AddComponent(obj, identity)
    model.AddBuildItem(group, identity)
    model.QueryWriter("3mf").WriteToFile(str(path))
    print("Exported", path.name, flush=True)


def main():
    stl_dir = OUTPUT / "STL"
    stl_dir.mkdir(parents=True, exist_ok=True)
    make_parts()
    assembly = {}
    manifest = {
        "status": "Provisional visual concept; not verified-fit replacements",
        "units": "mm",
        "axes": "X along cylinder; Y rear; Z up",
        "tessellation": {
            "linear_tolerance_mm": LINEAR_TOLERANCE,
            "angular_tolerance_radians": ANGULAR_TOLERANCE,
        },
        "parameters_mm": {
            "bed_length": BED_LENGTH, "bed_depth": BED_DEPTH,
            "shaft_center_z": SHAFT_Z,
            "record_length": RECORD_LENGTH, "record_od": RECORD_OD,
            "record_id": RECORD_ID,
        },
        "parts": [],
        "limitations": [
            "All TP-177 geometry and interfaces are provisional.",
            "No motor, lead screw, bearings, RFID pocket or hardware mounts designed.",
            "Smooth guide and mandrel axle are concept printable parts, not selected hardware.",
            "Pulley has no locking hub; carriage has no feed nut or travel stops.",
            "Record grooves are decorative concentric rings, not playable grooves.",
            "Large horn and wooden cabinet deliberately excluded.",
            "Printer and usable build volume unknown.",
        ],
    }
    for name, (solid, color, angles) in PARTS.items():
        path = stl_dir / f"{name}.stl"
        mesh = mesh_of(solid)
        transform = print_transform(mesh, angles)
        print_mesh = mesh.copy()
        print_mesh.apply_transform(transform)
        print_mesh.export(path)
        # Assemble the same tessellated parts; no separate display geometry.
        assembly[name] = (mesh, color)
        manifest["parts"].append({
            "name": name, "stl": f"STL/{name}.stl", "color": color,
            "assembly_to_print": transform.tolist(),
            "print_to_assembly": np.linalg.inv(transform).tolist(),
            "designed_print_bounds_mm": print_mesh.extents.tolist(),
        })
        print("Exported", path.name, flush=True)
    export_assembly(assembly, OUTPUT / "tp177-upper-concept.3mf")
    manifest_path = OUTPUT / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    preview(assembly, "assembled-front.png", "TP-177 upper mechanism | front", 24, -65)
    preview(assembly, "assembled-rear.png", "TP-177 upper mechanism | rear", 28, 120)
    preview(assembly, "assembled-top.png", "TP-177 upper mechanism | top", 89, -90)
    preview(assembly, "assembled-underside.png", "TP-177 upper mechanism | underside",
            -35, -65)
    exploded = {}
    for index, (name, (mesh, color)) in enumerate(assembly.items()):
        moved = mesh.copy()
        if name != "01-bedplate":
            moved.apply_translation((0, 0, 50 + index * 12))
        exploded[name] = (moved, color)
    preview(exploded, "exploded.png", "TP-177 upper mechanism | exploded parts",
            18, -65)
    print("Generated", len(assembly), "separate concept STLs.", flush=True)


if __name__ == "__main__":
    main()
