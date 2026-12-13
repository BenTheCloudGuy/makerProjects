"""Parametric breadboard tray and 45-degree Pi 3B / UNO R4 mounting panel."""

from math import cos, radians, sin

from build123d import (
    Align,
    Box,
    BuildPart,
    BuildSketch,
    Color,
    Compound,
    Cylinder,
    Locations,
    Mode,
    Plane,
    Polygon,
    Pos,
    Rot,
    add,
    extrude,
)

BREADBOARD_WIDTH = 165.0
BREADBOARD_DEPTH = 145.0
POCKET_CLEARANCE = 0.5
BASE_THICKNESS = 3.0
WALL_THICKNESS = 3.0
WALL_HEIGHT = 6.0
OUTER_WIDTH = 190.0
RAMP_ANGLE = 45.0
RAMP_LENGTH = 80.0
RAMP_THICKNESS = 4.0
RAMP_FRONT_Y = 165.0
RAMP_BASE_OVERLAP = 0.5
STANDOFF_HEIGHT = 6.0
PI_WIDTH, PI_DEPTH = 85.0, 56.0
UNO_WIDTH, UNO_DEPTH = 68.58, 53.34
PI_X = 12.0
UNO_X = 109.0
MIN_CORNER = (Align.MIN, Align.MIN, Align.MIN)
CYLINDER_BASE = (Align.CENTER, Align.CENTER, Align.MIN)

# Pi 3B official mechanical drawing; UNO coordinates from ABX00087 NC drills.
PI_HOLES = ((3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5))
UNO_HOLES = ((13.97, 2.54), (15.24, 50.80), (66.04, 7.62), (66.04, 35.56))

pocket_width = BREADBOARD_WIDTH + 2 * POCKET_CLEARANCE
pocket_depth = BREADBOARD_DEPTH + 2 * POCKET_CLEARANCE
pocket_x = (OUTER_WIDTH - pocket_width) / 2
pocket_y = WALL_THICKNESS
tray_rear_y = pocket_y + pocket_depth + WALL_THICKNESS
angle = radians(RAMP_ANGLE)
ramp_rear_y = RAMP_FRONT_Y + RAMP_LENGTH * cos(angle)
outer_depth = ramp_rear_y + WALL_THICKNESS
ramp_location = Pos(0, RAMP_FRONT_Y, BASE_THICKNESS - RAMP_BASE_OVERLAP) * Rot(X=RAMP_ANGLE)
pi_y = (RAMP_LENGTH - PI_DEPTH) / 2
uno_y = (RAMP_LENGTH - UNO_DEPTH) / 2
board_plane_z = RAMP_THICKNESS + STANDOFF_HEIGHT

pi_mounts = [(PI_X + PI_WIDTH - x, pi_y + PI_DEPTH - y) for x, y in PI_HOLES]
uno_mounts = [(UNO_X + UNO_WIDTH - x, uno_y + UNO_DEPTH - y) for x, y in UNO_HOLES]

with BuildPart() as ramp_part:
    Box(OUTER_WIDTH, RAMP_LENGTH, RAMP_THICKNESS, align=MIN_CORNER)
    for mounts, boss_radius in ((pi_mounts, 2.5), (uno_mounts, 3.0)):
        with Locations(*[(x, y, RAMP_THICKNESS) for x, y in mounts]):
            Cylinder(boss_radius, STANDOFF_HEIGHT, align=CYLINDER_BASE)
    for mounts, bore_radius in ((pi_mounts, 1.4), (uno_mounts, 1.6)):
        with Locations(*[(x, y, -0.5) for x, y in mounts]):
            Cylinder(
                bore_radius,
                board_plane_z + 1.0,
                align=CYLINDER_BASE,
                mode=Mode.SUBTRACT,
            )

with BuildPart() as body_part:
    Box(OUTER_WIDTH, outer_depth, BASE_THICKNESS, align=MIN_CORNER)
    with Locations((pocket_x - WALL_THICKNESS, 0, BASE_THICKNESS)):
        Box(
            pocket_width + 2 * WALL_THICKNESS,
            WALL_THICKNESS,
            WALL_HEIGHT,
            align=MIN_CORNER,
        )
    with Locations((pocket_x - WALL_THICKNESS, pocket_y, BASE_THICKNESS)):
        Box(WALL_THICKNESS, pocket_depth, WALL_HEIGHT, align=MIN_CORNER)
    with Locations((pocket_x + pocket_width, pocket_y, BASE_THICKNESS)):
        Box(WALL_THICKNESS, pocket_depth, WALL_HEIGHT, align=MIN_CORNER)
    with Locations((pocket_x - WALL_THICKNESS, tray_rear_y - WALL_THICKNESS, BASE_THICKNESS)):
        Box(
            pocket_width + 2 * WALL_THICKNESS,
            WALL_THICKNESS,
            WALL_HEIGHT,
            align=MIN_CORNER,
        )
    for rib_x in (0.0, 101.0, OUTER_WIDTH - WALL_THICKNESS):
        with BuildSketch(Plane.YZ.offset(rib_x)):
            Polygon(
                (RAMP_FRONT_Y, BASE_THICKNESS - 0.1),
                (ramp_rear_y, BASE_THICKNESS - 0.1),
                (ramp_rear_y, BASE_THICKNESS + RAMP_LENGTH * sin(angle) + 0.25),
                (RAMP_FRONT_Y, BASE_THICKNESS + 0.25),
                align=None,
            )
        extrude(amount=WALL_THICKNESS)
    with Locations(ramp_location):
        add(ramp_part.part)

result = body_part.part
result.label = "workshop_box"
result.color = Color(0.22, 0.28, 0.36)

with BuildPart() as pi_proxy:
    Box(PI_WIDTH, PI_DEPTH, 1.6, align=MIN_CORNER)
    with Locations(*[(PI_WIDTH - x, PI_DEPTH - y, -0.1) for x, y in PI_HOLES]):
        Cylinder(1.375, 1.8, align=CYLINDER_BASE, mode=Mode.SUBTRACT)
    with Locations((-2.0, 15.0, 1.6)):
        Box(21.0, 37.0, 16.0, align=MIN_CORNER)
pi_board = ramp_location * Pos(PI_X, pi_y, board_plane_z) * pi_proxy.part
pi_board.label = "Pi_3B_left"
pi_board.color = Color(0.12, 0.52, 0.25)

with BuildPart() as uno_proxy:
    Box(UNO_WIDTH, UNO_DEPTH, 1.6, align=MIN_CORNER)
    with Locations(*[(UNO_WIDTH - x, UNO_DEPTH - y, -0.1) for x, y in UNO_HOLES]):
        Cylinder(1.6, 1.8, align=CYLINDER_BASE, mode=Mode.SUBTRACT)
    with Locations((3.0, 0.5, 1.6), (3.0, UNO_DEPTH - 3.0, 1.6)):
        Box(48.0, 2.5, 8.5, align=MIN_CORNER)
    with Locations((UNO_WIDTH - 8.0, 7.0, 1.6)):
        Box(10.0, 9.0, 3.0, align=MIN_CORNER)
uno_board = ramp_location * Pos(UNO_X, uno_y, board_plane_z) * uno_proxy.part
uno_board.label = "UNO_R4_right"
uno_board.color = Color(0.12, 0.38, 0.66)

# The next three shapes are illustrative envelopes, not manufacturer assemblies.
breadboard = Pos(
    pocket_x + POCKET_CLEARANCE, pocket_y + POCKET_CLEARANCE, BASE_THICKNESS
) * Box(BREADBOARD_WIDTH, BREADBOARD_DEPTH, 9.0, align=MIN_CORNER)
breadboard.label = "Breadboard_165x145"
breadboard.color = Color(0.9, 0.88, 0.82)
power = Pos(pocket_x + 5.0, pocket_y + 75.0, BASE_THICKNESS + 9.0) * Box(
    35.56, 53.34, 18.0, align=MIN_CORNER
)
power.label = "Power_left"
power.color = Color(0.22, 0.22, 0.22)
esp32 = Pos(pocket_x + 109.0, pocket_y + 20.0, BASE_THICKNESS + 9.0) * Box(
    50.95, 28.51, 10.0, align=MIN_CORNER
)
esp32.label = "ESP32_right"
esp32.color = Color(0.28, 0.28, 0.3)

layout_preview = Compound(
    children=[result, breadboard, power, esp32, pi_board, uno_board]
)
layout_preview.label = "workshop_layout_preview_not_for_printing"

if not result.is_valid or len(result.solids()) != 1:
    raise ValueError(
        f"Body must be one valid solid; valid={result.is_valid}, "
        f"solid_bounds={[(tuple(s.bounding_box().min), tuple(s.bounding_box().max)) for s in result.solids()]}"
    )
if abs(result.bounding_box().size.X - OUTER_WIDTH) >= 0.001:
    raise ValueError(f"Unexpected body width: {result.bounding_box().size.X}")
if abs(result.bounding_box().size.Y - outer_depth) >= 0.001:
    raise ValueError(f"Unexpected body depth: {result.bounding_box().size.Y}")
if pocket_width < BREADBOARD_WIDTH + 1.0 or pocket_depth < BREADBOARD_DEPTH + 1.0:
    raise ValueError("Breadboard pocket needs at least 0.5 mm clearance per side")
if PI_X + PI_WIDTH >= UNO_X or UNO_X + UNO_WIDTH >= OUTER_WIDTH:
    raise ValueError("Board layout overlaps or exceeds the ramp width")

print(
    {
        "body_size_mm": tuple(round(v, 3) for v in result.bounding_box().size),
        "breadboard_pocket_mm": (pocket_width, pocket_depth),
        "ramp_angle_degrees": RAMP_ANGLE,
        "ramp_surface_mm": (OUTER_WIDTH, RAMP_LENGTH),
        "pi_mounts_local_xy": pi_mounts,
        "uno_mounts_local_xy": uno_mounts,
        "board_gap_mm": UNO_X - PI_X - PI_WIDTH,
    }
)
