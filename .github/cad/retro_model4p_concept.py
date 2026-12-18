"""Purpose: colored Model 4P-inspired retro concept. Tier: L0. Env: none."""

import json
from functools import lru_cache
from math import cos, radians, sin, tan
import trimesh
from build123d import (
    Align, Axis, Box, Circle, Compound, Keep, Plane, Polygon, Pos, Rectangle,
    RectangleRounded, extrude, fillet, loft, offset, split,
)
from PIL import Image, ImageColor

from render_retro import CREAM, DARK, OUTPUT, draw, export_3mf, label


WIDTH = 380.0
ORIGINAL_WIDTH = 355.0
LCD_DIAGONAL_MM = 9 * 25.4
LCD_WIDTH = LCD_DIAGONAL_MM * 4 / 5
LCD_HEIGHT = LCD_DIAGONAL_MM * 3 / 5
FACE_ANGLE = radians(10)
BASE_HEIGHT = 81.43
FRONT_BASE_Y = 36.93
DISPLAY_HEIGHT = 174.0
WALL = 3.0
FACE = Plane(
    origin=(0, FRONT_BASE_Y + tan(FACE_ANGLE) * (DISPLAY_HEIGHT - BASE_HEIGHT),
            DISPLAY_HEIGHT),
    x_dir=(1, 0, 0),
    z_dir=(0, -cos(FACE_ANGLE), sin(FACE_ANGLE)),
)
KEYBOARD = Plane(
    origin=(0, 6, 14),
    x_dir=(1, 0, 0),
    z_dir=(0, -sin(radians(8)), cos(radians(8))),
)
STEM = "retro-model4p-concept"


def rounded(width, height, radius, thickness):
    return extrude(RectangleRounded(width, height, radius), amount=thickness)


@lru_cache(maxsize=1)
def case_geometry():
    profile = Polygon(
        (-56.725, 0),
        (277.51 - tan(FACE_ANGLE) * BASE_HEIGHT, 0),
        (277.51, BASE_HEIGHT),
        (260.7, 251.27),
        (FRONT_BASE_Y + tan(FACE_ANGLE) * (281.29 - BASE_HEIGHT), 281.29),
        (FRONT_BASE_Y, BASE_HEIGHT),
        (60, 29),
        (-56.725, 15),
        align=None,
    )
    for y, z, radius in (
        (FRONT_BASE_Y + tan(FACE_ANGLE) * (281.29 - BASE_HEIGHT), 281.29, 30),
        (260.7, 251.27, 8), (277.51, BASE_HEIGHT, 14),
        (FRONT_BASE_Y, BASE_HEIGHT, 16), (60, 29, 14),
        (-56.725, 15, 5), (-56.725, 0, 5),
    ):
        corner = min(
            profile.vertices(),
            key=lambda vertex: abs(vertex.X - y) + abs(vertex.Y - z),
        )
        profile = fillet(corner, radius)
    side = Plane(origin=(-WIDTH / 2, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    outer = side.location * extrude(profile, amount=WIDTH)
    rounded_edges = [
        edge for edge in outer.edges().filter_by(Axis.X, reverse=True)
        if not (
            abs(edge.center().Z) < 0.0001
            and edge.bounding_box().size.Z < 0.0001
        )
    ]
    outer = fillet(rounded_edges, 4)
    return outer, profile, side


def case_cavity(clearance=0):
    _, profile, side = case_geometry()
    inset = WALL + clearance
    return side.location * Pos(0, 0, inset) * extrude(
        offset(profile, amount=-inset), amount=WIDTH - 2 * inset
    )


def case_skin():
    outer, _, _ = case_geometry()
    shell = outer - case_cavity()
    keyboard_opening = Pos(0, 11.5, 4) * Box(
        WIDTH - 2 * WALL, 127, 36, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    return shell - keyboard_opening


def upper_envelope():
    outer, profile, side = case_geometry()
    return (
        split(outer, bisect_by=Plane.XY.offset(BASE_HEIGHT), keep=Keep.TOP),
        profile, side,
    )


def bezel_return(clearance=0):
    return loft([
        Pos(0, 0, -10) * RectangleRounded(
            LCD_WIDTH + 6 + 2 * clearance, LCD_HEIGHT + 6 + 2 * clearance, 6 + clearance
        ),
        Pos(0, 0, 0.2) * RectangleRounded(204 + 2 * clearance, 148 + 2 * clearance, 10 + clearance),
    ], ruled=True)


def bezel_opening():
    return loft([
        Pos(0, 0, z) * RectangleRounded(width, height, radius)
        for z, width, height, radius in (
            (-11, LCD_WIDTH, LCD_HEIGHT, 3),
            (-10, LCD_WIDTH, LCD_HEIGHT, 3),
            (-6, 185, 138.5, 5),
            (-2, 191, 142, 9),
            (1, 193.8, 143.8, 11.8),
            (3, 194, 144, 12),
        )
    ])


def panel_cutouts(name, amount):
    if name == "left-control-panel":
        profile = Pos(0, 48) * Circle(6) + Pos(0, 13) * Circle(6)
        profile += Pos(0, -27) * RectangleRounded(15, 21, 1.5)
        profile += Pos(0, -60) * RectangleRounded(12, 9, 1)
    elif name == "right-dual-drive-panel":
        profile = (
            Pos(-16.5, 0) * RectangleRounded(28.6, 104.6, 1.8)
            + Pos(16.5, 0) * RectangleRounded(28.6, 104.6, 1.8)
        )
    else:
        raise ValueError(f"No cutout definition for {name}")
    return extrude(profile, amount=amount)


def upper_shell():
    outer, _, side = case_geometry()
    shell = split(case_skin(), bisect_by=Plane.XY.offset(BASE_HEIGHT), keep=Keep.TOP)
    shell -= FACE.location * bezel_return(clearance=0.25)
    for name, width, x in (
        ("left-control-panel", 48, -142),
        ("right-dual-drive-panel", 64, 142),
    ):
        placement = FACE.location * Pos(x, 0, 0)
        backing = Pos(0, 0, -7) * rounded(width + 6.4, 160.4, 10.2, 6.5)
        shell += (placement * backing) & outer
        pocket = Pos(0, 0, -5) * rounded(width + 0.4, 154.4, 7.2, 6)
        shell -= placement * pocket
        shell -= placement * Pos(0, 0, 1) * panel_cutouts(name, -9)
    for height in range(120, 171, 6):
        vent = side.location * Pos(210, height, -1) * rounded(60, 2.4, 1, WIDTH + 2)
        shell -= vent
    print("Constructed replacement upper shell", flush=True)
    return shell


def front_panels():
    bezel = rounded(210, 154, 12, 2) + bezel_return()
    bezel -= bezel_opening()
    control_panel = rounded(48, 154, 7, 2)
    control_panel -= panel_cutouts("left-control-panel", 2)
    drive_panel = rounded(64, 154, 7, 2)
    drive_panel -= panel_cutouts("right-dual-drive-panel", 2)
    return {
        "centered-lcd-bezel": (bezel, 0),
        "left-control-panel": (control_panel, -142),
        "right-dual-drive-panel": (drive_panel, 142),
    }


def main():
    original = trimesh.load(OUTPUT / "retro-assembled.glb", force="scene")
    assembly = {}
    for node in original.graph.nodes_geometry:
        if node != "lower_body":
            continue
        transform, geometry = original.graph[node]
        mesh = original.geometry[geometry].copy()
        mesh.apply_transform(transform)
        mesh.vertices[:, 0] *= WIDTH / ORIGINAL_WIDTH
        assembly[node] = (mesh, CREAM)

    def add(name, shape, color, x=0, height=0, depth=0, plane=FACE):
        placed = plane.location * Pos(x, height, depth) * shape
        vertices, triangles = placed.tessellate(0.08, 0.08)
        mesh = trimesh.Trimesh(
            vertices=[tuple(vertex) for vertex in vertices],
            faces=triangles,
        )
        assembly[name] = (mesh, color)

    shell = upper_shell()
    add("continuous-rounded-upper-shell", shell, CREAM, plane=Plane.XY)
    for name, (shape, x) in front_panels().items():
        add(name, shape, DARK, x=x)
    add("9-inch-4-by-3-active-display", rounded(LCD_WIDTH, LCD_HEIGHT, 3, 1),
        "#183e36", depth=-1)

    for name, height in (("brightness", 48), ("contrast", 13)):
        add(name + "-knob-base", extrude(Circle(9), amount=2),
            "#15191d", x=-142, height=height, depth=2)
        add(name + "-rotary-knob", extrude(Circle(7), amount=9),
            "#555a5c", x=-142, height=height, depth=4)
        add(name + "-indicator", rounded(1.3, 4, 0.4, 0.3),
            "#e9e1cf", x=-142, height=height + 3, depth=13)
    add("power-switch-surround", rounded(19, 25, 2, 2),
        "#111518", x=-142, height=-27, depth=2)
    add("red-power-rocker", rounded(13, 19, 1.5, 4),
        "#ae292c", x=-142, height=-27, depth=4)
    add("power-on-mark", rounded(1.4, 4, 0.4, 0.3),
        "#f3e5ce", x=-142, height=-22, depth=8)
    add("reset-surround", rounded(18, 12, 2, 2),
        "#111518", x=-142, height=-60, depth=2)
    add("reset-button", rounded(10, 7, 1, 3),
        "#747a77", x=-142, height=-60, depth=4)

    for index, x in enumerate((125.5, 158.5), start=1):
        prefix = f"drive-{index}"
        add(prefix + "-provisional-housing", rounded(28, 104, 1.5, -146),
            "#626568", x=x)
        add(prefix + "-3-5-inch-face", rounded(28, 104, 1.5, 3),
            "#303539", x=x)
        add(prefix + "-disk-slot", rounded(2.5, 89, 0.7, 0.5),
            "#080b0c", x=x - 5, depth=3)
        add(prefix + "-slot-edge", rounded(0.8, 84, 0.3, 0.6),
            "#737a7b", x=x - 6.7, depth=3)
        add(prefix + "-eject-button", rounded(6, 9, 0.8, 2),
            "#858d8b", x=x + 7, height=-41, depth=3)
        add(prefix + "-activity-led", extrude(Circle(1.2), amount=0.5),
            "#48a85b", x=x + 7, height=41, depth=3)

    add("provisional-integrated-keyboard-base", rounded(330, 110, 4, 4),
        DARK, plane=KEYBOARD)
    for row in range(5):
        keys = []
        if row == 0:
            layout = [(-137.5, 25), (-110, 25), (-38, 114),
                      (37, 25), (65, 25), (93, 25), (128, 40)]
        else:
            layout = [(column * 20 - 140, 18) for column in range(15)]
        for x, width in layout:
            keys.append(Pos(x, row * 20 - 40) * rounded(width, 18, 1.5, 8))
        add(f"provisional-keyboard-row-{row + 1}", Compound(children=keys),
            "#dfd6bf", depth=4, plane=KEYBOARD)

    OUTPUT.mkdir(exist_ok=True)
    export_3mf(assembly, OUTPUT / f"{STEM}.3mf")
    scene = trimesh.Scene()
    for name, (mesh, color) in assembly.items():
        mesh.visual.face_colors = [*ImageColor.getrgb(color), 255]
        scene.add_geometry(mesh, node_name=name, geom_name=name)
    scene.units = "mm"
    scene.export(OUTPUT / f"{STEM}.glb")
    for suffix, elevation, azimuth in (
        ("", 19, -65), ("-front", 10, -90), ("-right", 25, -25),
        ("-rear", 25, 115), ("-top", 70, -65),
    ):
        image = Image.new("RGB", (1920, 1600), "#edf0f2")
        image.paste(draw(list(assembly.values()), 1800, 1320, elevation, azimuth),
                    (60, 130))
        label(image, (960, 45), "Retro computer | Model 4P-inspired concept", 34)
        label(image, (960, 1510),
              "380 mm wide | centered 9-inch 4:3 LCD | provisional hardware, not print-ready", 22)
        image.save(OUTPUT / f"{STEM}{suffix}.png")
        print("Rendered", suffix or "perspective", flush=True)
    manifest = {
        "status": "Visual concept only; hardware fit and mounting are unverified",
        "width_mm": WIDTH,
        "previous_nominal_width_mm": ORIGINAL_WIDTH,
        "lcd_active_area_mm": [LCD_WIDTH, LCD_HEIGHT],
        "lcd_center_x_mm": 0,
        "lcd_center_height_mm": DISPLAY_HEIGHT,
        "drive_orientation": "Two vertical 3.5-inch drives side by side",
        "provisional_drive_housing_mm": [28, 104, 146],
        "controls": ["brightness rotary", "contrast rotary", "power rocker", "reset"],
        "source": "Original lower tray plus a replacement parametric build123d upper shell",
        "upper_shell": {
            "construction": "One hollow solid with integrated front, top, sides and rear",
            "wall_mm": WALL,
            "brep_valid": shell.is_valid,
            "solid_count": len(shell.solids()),
            "mesh_watertight": bool(assembly["continuous-rounded-upper-shell"][0].is_watertight),
        },
        "limitations": [
            "The original lower tray is widened in X for visualization.",
            "The upper shell replaces all original upper-body and display-cutout meshes.",
            "Mounts, fasteners and the upper-to-lower seam are not engineered for printing.",
            "LCD module housing, hardware mounts, drive clearance and wiring are unverified.",
            "Keyboard and drive geometry are illustrative hardware envelopes.",
            "Original STLs and the original colored assembly are unchanged.",
        ],
        "objects": list(assembly),
    }
    (OUTPUT / f"{STEM}.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Exported concept: {len(assembly)} named objects", flush=True)


if __name__ == "__main__":
    main()
