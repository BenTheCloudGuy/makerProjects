"""Rough workshop layout with provisional hardware mounts."""

from math import cos, radians, sin

from build123d import (
    Align,
    Box,
    BuildPart,
    BuildSketch,
    Color,
    Compound,
    Cylinder,
    Face,
    Locations,
    Mode,
    Plane,
    Polygon,
    Pos,
    Rot,
    Wire,
    add,
    extrude,
)

BREADBOARD_WIDTH = 165.0
BREADBOARD_DEPTH = 125.0
BREADBOARD_HEIGHT = 7.0
RIGHT_BOARD_WIDTH, RIGHT_BOARD_DEPTH = 55.0, 165.0
RIGHT_BOARD_INSERTION = 25.4
RAIL_DEPTH = 11.0
POCKET_CLEARANCE = 0.5
BASE_THICKNESS = 3.0
WALL_THICKNESS = 3.0
WALL_HEIGHT = BREADBOARD_HEIGHT
OUTER_WIDTH = 254.0
RAMP_ANGLE = 45.0
RAMP_THICKNESS = 4.0
RAMP_BASE_OVERLAP = 0.5
STANDOFF_HEIGHT = 6.0
ESP_WIDTH, ESP_DEPTH = 66.0, 63.0
UNO_WIDTH, UNO_DEPTH = 68.58, 53.34
UNO_CENTER_X, ESP_X = 48.67, 98.0
PSU_X, PSU_BODY_WIDTH, PSU_LENGTH, PSU_HEIGHT = 22.0, 117.0, 50.0, 35.0
PSU_WING_WIDTH, PSU_WING_LENGTH, PSU_WING_INSET = 9.0, 39.0, 4.0
PSU_TOP_GAP = 5.0
PSU_BORE_RADIUS = 1.6
PSU_BORE_EDGE_GAP, PSU_BORE_END_INSET = 1.0, 7.0
PSU_WIRE_DIAMETER, PSU_WIRE_WING_GAP = 15.0, 1.0
LEFT_WIRE_WIDTH, LEFT_WIRE_HEIGHT = 50.0, 15.0
LEFT_WIRE_FLOOR_GAP, LEFT_WIRE_REAR_GAP = 5.0, 10.0
METER_LEDGE_X, METER_LEDGE_Y, METER_LEDGE_SPAN = 178.0, 31.0, 68.0
METER_WIDTH, METER_LENGTH, METER_THICKNESS = 65.0, 130.0, 32.0
LEDGE_SETBACK, LEDGE_WIDTH, LEDGE_DEPTH = 3.0, 14.0, 3.5
METER_SLOT_WIDTH, METER_SLOT_HEIGHT, METER_SLOT_OFFSET = 45.0, 5.0, 95.0
FEED_WIDTH, FEED_TOP = 57.15, 27.4
LCD_WIDTH, LCD_LENGTH = 80.0, 36.0
LCD_PANEL_WIDTH, LCD_PANEL_LENGTH = 90.0, 42.0
LOGO_X, LOGO_Y, LOGO_HEIGHT = 7.0, 7.0, 0.6
HOLDER_WIDTH, HOLDER_DEPTH, HOLDER_HEIGHT = 85.0, 65.0, 112.0
HOLDER_WALL = 3.0
HOLDER_RAIL_SPACING = 40.0
HOLDER_RAIL_START, HOLDER_RAIL_END = 18.0, 78.0
HOLDER_RAIL_DEPTH, HOLDER_RAIL_GAP = 5.0, 0.4
HOLDER_RAIL_ROOT_HALF, HOLDER_RAIL_TIP_HALF = 5.0, 8.25
TRACK_DEPTH, TRACK_OUTER_HALF = 5.0, 12.0
TRACK_INNER_HALF, TRACK_MOUTH_HALF = 9.0, 5.5
TRACK_START, TRACK_END = 18.0, 86.0
COVER_THICKNESS, COVER_CLEARANCE = 2.6, 0.3
GUIDE_REACH, COVER_LIP_HEIGHT = 8.0, 3.0
DIVIDER_X, DIVIDER_FRAME, DIVIDER_RIB = 91.0, 8.0, 7.0
DIVIDER_OPENING_DEPTH = 68.15
MIN_CORNER = (Align.MIN, Align.MIN, Align.MIN)
CYLINDER_BASE = (Align.CENTER, Align.CENTER, Align.MIN)

# ESP32: provisional 3 mm corner insets, NOT measured hole locations.
ESP_HOLES = ((3.0, 3.0), (63.0, 3.0), (3.0, 60.0), (63.0, 60.0))
# UNO coordinates from ABX00087 NC drills, with connectors at native X=0.
UNO_HOLES = ((13.97, 2.54), (15.24, 50.80), (66.04, 7.62), (66.04, 35.56))

pocket_width = BREADBOARD_WIDTH + 2 * POCKET_CLEARANCE
pocket_depth = BREADBOARD_DEPTH + 2 * POCKET_CLEARANCE
meter_center_x = METER_LEDGE_X + METER_LEDGE_SPAN / 2
meter_x = meter_center_x - METER_WIDTH / 2
meter_y = METER_LEDGE_Y - LEDGE_SETBACK + LEDGE_DEPTH
meter_slot_y = meter_y + METER_SLOT_OFFSET
ramp_length = meter_y + METER_LENGTH
psu_y = ramp_length - PSU_TOP_GAP - PSU_LENGTH
psu_body_x = PSU_X + PSU_WING_WIDTH
psu_right_wing_x = psu_body_x + PSU_BODY_WIDTH
psu_wire_center = (PSU_X - PSU_WIRE_WING_GAP - PSU_WIRE_DIAMETER / 2,
                   psu_y + PSU_LENGTH / 2)
right_pocket_width = RIGHT_BOARD_WIDTH + 2 * POCKET_CLEARANCE
right_pocket_x = meter_center_x - right_pocket_width / 2
pocket_x = right_pocket_x - WALL_THICKNESS - pocket_width
pocket_rear_y = 186.0
pocket_y = pocket_rear_y - pocket_depth
feed_x = meter_center_x - FEED_WIDTH / 2
tray_rear_y = pocket_rear_y + WALL_THICKNESS
angle = radians(RAMP_ANGLE)
# Extend the sloped face just below the floor so the square panel end is buried.
ramp_toe_extension = (RAMP_THICKNESS * cos(angle) - RAMP_BASE_OVERLAP + 0.1) / sin(angle)
ramp_front_y = tray_rear_y + 12.0
ramp_face_floor_y = ramp_front_y + (RAMP_BASE_OVERLAP * cos(angle) - RAMP_THICKNESS) / sin(angle)
right_board_y = ramp_face_floor_y - RIGHT_BOARD_DEPTH
right_pocket_y = right_board_y - POCKET_CLEARANCE
ramp_rear_y = ramp_front_y + ramp_length * cos(angle)
ramp_rear_z = BASE_THICKNESS - RAMP_BASE_OVERLAP + ramp_length * sin(angle)
ramp_top_z = ramp_rear_z + RAMP_THICKNESS * cos(angle)
divider_sill_z = BASE_THICKNESS + DIVIDER_FRAME
divider_opening_start = ramp_front_y + DIVIDER_FRAME * (1 + cos(angle)) / sin(angle) * cos(angle)
divider_opening_end = divider_opening_start + DIVIDER_OPENING_DEPTH
divider_rib_y = (divider_opening_start + divider_opening_end) / 2
cover_front_y = ramp_rear_y + COVER_CLEARANCE
right_pocket_depth = cover_front_y - right_pocket_y
cover_rear_y = cover_front_y + COVER_THICKNESS
cover_height = ramp_top_z - BASE_THICKNESS
guide_rear_y = cover_rear_y + COVER_CLEARANCE
guide_outer_y = guide_rear_y + WALL_THICKNESS
holder_x = min(meter_center_x - HOLDER_WIDTH / 2,
               OUTER_WIDTH - GUIDE_REACH - COVER_CLEARANCE - HOLDER_WIDTH)
holder_lift = COVER_LIP_HEIGHT + COVER_CLEARANCE
holder_rail_centers = (meter_center_x - HOLDER_RAIL_SPACING / 2,
                       meter_center_x + HOLDER_RAIL_SPACING / 2)
holder_standoff = HOLDER_RAIL_DEPTH + HOLDER_RAIL_GAP
track_stop_top = holder_lift + HOLDER_RAIL_START + holder_standoff
ramp_location = Pos(0, ramp_front_y, BASE_THICKNESS - RAMP_BASE_OVERLAP) * Rot(X=RAMP_ANGLE)
lcd_x = right_pocket_x - WALL_THICKNESS - LCD_PANEL_WIDTH
lcd_front_y = pocket_y - WALL_THICKNESS - LCD_PANEL_LENGTH * cos(angle)
base_front_y = lcd_front_y - 5.0
lcd_location = Pos(lcd_x, lcd_front_y, BASE_THICKNESS - RAMP_BASE_OVERLAP) * Rot(X=RAMP_ANGLE)
board_plane_z = RAMP_THICKNESS + STANDOFF_HEIGHT
breadboard_top_z = BASE_THICKNESS + BREADBOARD_HEIGHT
psu_bottom_z = (ramp_location * Pos(0, psu_y, RAMP_THICKNESS)).position.Z
controller_center_z = (breadboard_top_z + psu_bottom_z) / 2
controller_plane_origin_z = (ramp_location * Pos(0, 0, board_plane_z)).position.Z
controller_center_y = (controller_center_z - controller_plane_origin_z) / sin(angle)
psu_bore_inset = PSU_BORE_EDGE_GAP + PSU_BORE_RADIUS
psu_mounts = [
    (x, psu_y + PSU_WING_INSET + y)
    for x in (PSU_X + psu_bore_inset, psu_right_wing_x + PSU_WING_WIDTH - psu_bore_inset)
    for y in (PSU_BORE_END_INSET, PSU_WING_LENGTH - PSU_BORE_END_INSET)
]

# The ESP32 USB end stays upslope; the UNO keeps its native left-facing orientation.
esp_y = controller_center_y - ESP_WIDTH / 2
esp_mounts = [(ESP_X + y, esp_y + ESP_WIDTH - x) for x, y in ESP_HOLES]
uno_x = UNO_CENTER_X - UNO_WIDTH / 2
uno_y = controller_center_y - UNO_DEPTH / 2
uno_mounts = [(uno_x + x, uno_y + y) for x, y in UNO_HOLES]
esp_location = (
    ramp_location * Pos(ESP_X, esp_y + ESP_WIDTH, board_plane_z) * Rot(Z=-90)
)
uno_location = ramp_location * Pos(uno_x, uno_y, board_plane_z)

def add_supports(start_y, length, rib_positions, *, flush_top=False):
    end_y = start_y + length * cos(angle)
    rear_offset = -RAMP_BASE_OVERLAP if flush_top else 0.25
    for rib_x in rib_positions:
        with BuildSketch(Plane.YZ.offset(rib_x)) as web:
            Polygon(
                (start_y, BASE_THICKNESS - 0.1),
                (end_y, BASE_THICKNESS - 0.1),
                (end_y, BASE_THICKNESS + length * sin(angle) + rear_offset),
                (start_y, BASE_THICKNESS + 0.25),
                align=None,
            )
        extrude(web.sketch, amount=WALL_THICKNESS)


def add_pocket_walls(x, y, width, depth, *, rear_wall=True, right_wall=True):
    with Locations((x - WALL_THICKNESS, y - WALL_THICKNESS, BASE_THICKNESS)):
        Box(width + 2 * WALL_THICKNESS, WALL_THICKNESS, WALL_HEIGHT, align=MIN_CORNER)
    if rear_wall:
        with Locations((x - WALL_THICKNESS, y + depth, BASE_THICKNESS)):
            Box(width + 2 * WALL_THICKNESS, WALL_THICKNESS, WALL_HEIGHT, align=MIN_CORNER)
    with Locations((x - WALL_THICKNESS, y, BASE_THICKNESS)):
        Box(WALL_THICKNESS, depth, WALL_HEIGHT, align=MIN_CORNER)
    if right_wall:
        with Locations((x + width, y, BASE_THICKNESS)):
            Box(WALL_THICKNESS, depth, WALL_HEIGHT, align=MIN_CORNER)


def openworkshops_logo():
    # Traced artwork in millimeters: outer outline first, followed by any letter counters.
    outlines = (
        ("0.15,13.90 1.07,13.89 1.14,12.43 2.49,11.48 2.61,6.58 3.09,5.81 4.10,5.41 5.17,5.63 "
         "5.79,6.31 6.11,9.27 7.25,8.66 8.39,9.24 8.52,6.78 9.40,5.56 10.54,5.41 11.42,5.84 "
         "11.98,7.12 11.99,11.42 13.36,12.36 13.43,13.89 14.29,13.90 14.40,6.78 13.65,4.77 "
         "12.22,3.61 10.48,3.19 8.66,3.48 7.25,4.43 5.78,3.48 4.43,3.19 3.02,3.34 1.68,3.95 0.66,5.04 0.11,6.58",),
        ("7.31,21.89 12.63,18.54 12.66,12.89 7.19,9.53 1.95,12.81 1.85,13.57 1.95,18.62",
         "6.92,19.09 5.57,18.62 4.84,17.95 4.28,16.86 4.13,15.31 4.35,14.30 5.10,13.13 6.38,12.41 "
         "7.79,12.33 9.09,12.89 9.89,13.83 10.30,14.91 10.30,16.45 9.75,17.80 9.00,18.57"),
        ("1.96,2.01 64.14,2.05 64.37,1.54 64.14,1.31 2.15,1.31 1.92,1.41",),
        ("17.63,19.07 19.41,19.02 20.55,18.55 21.32,17.86 22.12,16.19 22.04,13.70 20.95,12.06 "
         "19.41,11.32 17.39,11.47 15.78,12.74 15.74,8.19 14.71,8.10 14.69,16.45 15.78,18.23",
         "18.00,18.08 16.84,17.60 16.11,16.72 15.82,14.51 16.17,13.57 16.99,12.68 17.86,12.33 "
         "18.94,12.33 19.95,12.81 20.50,13.43 20.98,15.58 20.57,16.86 19.95,17.56 19.01,18.01"),
        ("19.78,11.22 21.29,11.03 22.70,10.17 23.39,9.27 23.87,7.86 23.79,6.18 22.80,4.37 "
         "21.62,3.55 20.08,3.19 18.60,3.41 17.36,4.10 16.30,5.44 15.89,7.19 16.24,8.86 16.79,9.77 18.40,10.96",
         "19.34,10.02 18.31,9.54 17.65,8.73 17.30,7.59 17.38,6.38 17.93,5.28 18.54,4.75 "
         "19.48,4.40 20.75,4.49 21.62,5.01 22.25,5.84 22.53,6.78 22.44,8.06 22.10,8.89 21.22,9.75"),
        ("26.16,18.80 27.74,18.75 29.25,17.93 29.97,16.79 30.25,14.71 24.65,14.54 24.70,13.70 "
         "26.06,12.41 29.21,12.16 29.21,11.13 25.72,11.40 24.51,12.06 23.49,13.36 23.20,15.45 23.55,16.72 24.58,18.10",
         "26.33,17.81 24.98,16.88 24.53,15.38 28.95,15.39 28.82,16.45 28.14,17.42 27.20,17.83"),
        ("27.03,10.95 29.28,10.96 29.37,10.01 27.87,9.89 27.18,9.47 27.02,3.49 25.72,3.40 25.69,9.40 26.09,10.34",),
        ("30.71,14.30 31.93,14.24 32.10,7.83 34.12,7.88 36.06,10.96 37.52,11.01 35.52,7.66 36.53,7.08 "
         "37.29,6.18 37.70,5.04 37.73,3.43 36.41,3.43 36.36,4.77 36.01,5.71 35.39,6.33 34.18,6.68 "
         "32.09,6.65 31.99,3.49 30.69,3.44",),
        ("35.16,19.01 37.34,18.62 38.77,17.13 39.05,16.05 38.95,11.34 37.85,11.42 37.69,16.52 "
         "37.00,17.49 35.93,17.96 34.79,17.88 33.63,16.92 33.34,16.12 33.34,11.48 32.09,11.42 "
         "32.07,15.98 32.36,17.13 33.24,18.28",),
        ("41.13,11.01 45.09,10.95 45.00,9.91 41.64,9.90 41.10,9.70 40.74,9.13 40.81,8.53 41.30,8.05 "
         "44.12,7.87 45.41,7.05 45.76,5.98 45.68,5.10 45.23,4.23 44.46,3.62 43.65,3.39 39.60,3.49 "
         "39.69,4.53 43.59,4.60 44.15,4.97 44.42,5.57 44.20,6.31 43.72,6.66 41.17,6.77 40.36,7.04 "
         "39.68,7.66 39.39,8.46 39.48,9.60 40.03,10.44",),
        ("47.63,14.30 48.92,14.24 48.96,10.20 50.23,11.03 51.78,11.24 53.19,10.83 54.28,9.81 "
         "54.83,7.99 54.79,3.43 53.46,3.44 53.34,8.60 52.65,9.57 51.51,10.04 50.44,9.95 49.28,9.07 "
         "48.93,7.99 48.92,3.49 47.62,3.44",),
        ("50.92,13.16 80.99,13.20 81.16,12.56 51.04,12.39",),
        ("60.14,11.22 61.72,11.09 63.20,10.31 64.09,9.20 64.57,7.66 64.49,6.31 63.73,4.68 "
         "62.66,3.75 61.38,3.26 59.77,3.26 58.27,3.90 57.14,5.10 56.59,6.78 56.80,8.60 57.52,9.87 58.63,10.76",
         "59.97,10.02 59.15,9.67 58.35,8.80 58.00,7.79 58.00,6.65 58.35,5.64 59.08,4.84 "
         "59.84,4.47 61.05,4.40 62.07,4.84 62.87,5.78 63.16,7.79 62.67,9.00 61.99,9.69 61.11,10.04"),
        ("69.74,11.22 71.79,10.96 73.27,9.83 74.04,8.06 73.95,5.84 72.93,4.13 71.19,3.26 69.11,3.48 "
         "67.70,4.64 67.65,0.20 66.42,0.11 66.47,8.53 67.56,10.31 68.64,10.96",
         "69.64,10.02 68.75,9.60 68.08,8.86 67.73,7.99 67.73,6.45 68.75,4.84 69.71,4.42 70.58,4.40 "
         "71.54,4.77 72.34,5.64 72.76,6.92 72.69,7.92 71.72,9.55 70.72,10.04"),
        ("77.33,11.01 81.29,10.95 81.19,9.91 77.84,9.90 77.16,9.57 76.87,8.93 77.50,8.05 "
         "80.59,7.80 81.61,6.98 81.89,6.31 81.75,4.77 80.46,3.55 75.80,3.49 75.89,4.53 79.38,4.54 "
         "80.14,4.77 80.55,5.44 80.47,6.18 79.99,6.63 77.03,6.84 75.81,7.72 75.52,8.80 75.74,9.81 76.40,10.61",),
    )
    def trace(loop):
        return Wire.make_polygon([tuple(map(float, point.split(","))) for point in loop.split()])

    return tuple(Face(trace(outer), [trace(hole) for hole in holes]) for outer, *holes in outlines)


with BuildPart() as ramp_part:
    with Locations((0, -ramp_toe_extension, 0)):
        Box(OUTER_WIDTH, ramp_length + ramp_toe_extension, RAMP_THICKNESS, align=MIN_CORNER)
    for mounts, boss_radius in ((esp_mounts, 3.0), (uno_mounts, 3.0)):
        with Locations(*[(x, y, RAMP_THICKNESS) for x, y in mounts]):
            Cylinder(boss_radius, STANDOFF_HEIGHT, align=CYLINDER_BASE)
    for mounts, bore_radius in ((esp_mounts, 1.6), (uno_mounts, 1.6)):
        with Locations(*[(x, y, -0.5) for x, y in mounts]):
            Cylinder(
                bore_radius,
                board_plane_z + 1.0,
                align=CYLINDER_BASE,
                mode=Mode.SUBTRACT,
            )
    for x, y in (
        (psu_body_x, psu_y),
        (psu_right_wing_x - LEDGE_WIDTH, psu_y),
        (METER_LEDGE_X + 1, METER_LEDGE_Y),
        (METER_LEDGE_X + METER_LEDGE_SPAN - 1 - LEDGE_WIDTH, METER_LEDGE_Y),
    ):
        with Locations((x, y - LEDGE_SETBACK, RAMP_THICKNESS)):
            Box(LEDGE_WIDTH, LEDGE_DEPTH, 6, align=MIN_CORNER)
    with Locations((meter_center_x - METER_SLOT_WIDTH / 2,
                    meter_slot_y - METER_SLOT_HEIGHT / 2, -0.5)):
        Box(METER_SLOT_WIDTH, METER_SLOT_HEIGHT, RAMP_THICKNESS + 1,
            align=MIN_CORNER, mode=Mode.SUBTRACT)
    with Locations(*[(x, y, -0.5) for x, y in psu_mounts]):
        Cylinder(PSU_BORE_RADIUS, RAMP_THICKNESS + 1, align=CYLINDER_BASE, mode=Mode.SUBTRACT)
    with Locations((*psu_wire_center, -0.5)):
        Cylinder(PSU_WIRE_DIAMETER / 2, RAMP_THICKNESS + 1,
                 align=CYLINDER_BASE, mode=Mode.SUBTRACT)
    with Locations((feed_x, -ramp_toe_extension - 0.1, -0.5)):
        Box(FEED_WIDTH, FEED_TOP + ramp_toe_extension + 0.1, RAMP_THICKNESS + 1,
            align=MIN_CORNER, mode=Mode.SUBTRACT)

lcd_board_x = (LCD_PANEL_WIDTH - LCD_WIDTH) / 2
lcd_board_y = (LCD_PANEL_LENGTH - LCD_LENGTH) / 2
lcd_holes = [(lcd_board_x + x, lcd_board_y + y) for x in (3, 77) for y in (3, 33)]
with BuildPart() as lcd_panel:
    with Locations((0, -ramp_toe_extension, 0)):
        Box(LCD_PANEL_WIDTH, LCD_PANEL_LENGTH + ramp_toe_extension, RAMP_THICKNESS, align=MIN_CORNER)
    with Locations((13, 7, -0.5)):
        Box(64, 28, RAMP_THICKNESS + 1, align=MIN_CORNER, mode=Mode.SUBTRACT)
    with Locations(*[(x, y, RAMP_THICKNESS) for x, y in lcd_holes]):
        Cylinder(3, STANDOFF_HEIGHT, align=CYLINDER_BASE)
    with Locations(*[(x, y, -0.5) for x, y in lcd_holes]):
        Cylinder(1.6, board_plane_z + 1, align=CYLINDER_BASE, mode=Mode.SUBTRACT)

with BuildPart() as body_part:
    with Locations((0, base_front_y, 0)):
        Box(OUTER_WIDTH, guide_outer_y - base_front_y, BASE_THICKNESS, align=MIN_CORNER)
    with BuildSketch(Plane.XY.offset(BASE_THICKNESS - 0.1)) as logo:
        with Locations((LOGO_X, base_front_y + LOGO_Y)):
            add(openworkshops_logo())
    extrude(logo.sketch, amount=LOGO_HEIGHT + 0.1)
    add_pocket_walls(pocket_x, pocket_y, pocket_width, pocket_depth, right_wall=False)
    add_pocket_walls(right_pocket_x, right_pocket_y, right_pocket_width, right_pocket_depth,
                     rear_wall=False)
    add_supports(ramp_front_y, ramp_length, (0.0, DIVIDER_X, OUTER_WIDTH - WALL_THICKNESS))
    add_supports(lcd_front_y, LCD_PANEL_LENGTH, (lcd_x, lcd_x + LCD_PANEL_WIDTH - WALL_THICKNESS),
                 flush_top=True)
    with Locations(ramp_location):
        add(ramp_part.part)
    with BuildSketch(Plane.YZ) as ramp_end:
        Polygon(
            (ramp_rear_y, ramp_rear_z),
            (ramp_rear_y, ramp_top_z),
            (ramp_rear_y - RAMP_THICKNESS * sin(angle), ramp_top_z),
            align=None,
        )
    extrude(ramp_end.sketch, amount=OUTER_WIDTH)
    with Locations(lcd_location):
        add(lcd_panel.part)
    # Trim the extended LCD toe at the tray's front edge.
    with Locations((lcd_x, base_front_y - RAMP_THICKNESS, 0)):
        Box(LCD_PANEL_WIDTH, RAMP_THICKNESS, BASE_THICKNESS + RAMP_THICKNESS,
            align=MIN_CORNER, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.YZ.offset(DIVIDER_X - 0.1)) as wire_opening:
        for start, end in (
            (divider_opening_start, divider_rib_y - DIVIDER_RIB / 2),
            (divider_rib_y + DIVIDER_RIB / 2, divider_opening_end),
            (divider_opening_end + DIVIDER_FRAME, ramp_rear_y - DIVIDER_FRAME),
        ):
            start_z = divider_sill_z + (start - divider_opening_start) * sin(angle) / cos(angle)
            end_z = divider_sill_z + (end - divider_opening_start) * sin(angle) / cos(angle)
            profile = [(start, divider_sill_z), (end, divider_sill_z), (end, end_z)]
            if start > divider_opening_start:
                profile.append((start, start_z))
            Polygon(*profile, align=None)
    extrude(wire_opening.sketch, amount=WALL_THICKNESS + 0.2, mode=Mode.SUBTRACT)
    with Locations((-0.1, ramp_rear_y - LEFT_WIRE_REAR_GAP - LEFT_WIRE_WIDTH,
                    BASE_THICKNESS + LEFT_WIRE_FLOOR_GAP)):
        Box(WALL_THICKNESS + 0.2, LEFT_WIRE_WIDTH, LEFT_WIRE_HEIGHT,
            align=MIN_CORNER, mode=Mode.SUBTRACT)
    for lip_y in (ramp_rear_y - WALL_THICKNESS, guide_rear_y):
        with Locations((0, lip_y, 0)):
            Box(OUTER_WIDTH, WALL_THICKNESS, BASE_THICKNESS + COVER_LIP_HEIGHT,
                align=MIN_CORNER)
    for guide_x, side_x in ((0, 0), (OUTER_WIDTH - GUIDE_REACH, OUTER_WIDTH - WALL_THICKNESS)):
        with Locations((side_x, ramp_rear_y - 0.1, 0)):
            Box(WALL_THICKNESS, guide_outer_y - ramp_rear_y + 0.1,
                ramp_top_z, align=MIN_CORNER)
        with Locations((guide_x, ramp_rear_y - WALL_THICKNESS, 0)):
            Box(GUIDE_REACH, WALL_THICKNESS, ramp_top_z, align=MIN_CORNER)
        with Locations((guide_x, guide_rear_y, 0)):
            Box(GUIDE_REACH, WALL_THICKNESS, ramp_top_z, align=MIN_CORNER)

result = body_part.part
result.label = "workshop_box"
result.color = Color(0.22, 0.28, 0.36)

with BuildPart() as cover_part:
    with Locations((WALL_THICKNESS + COVER_CLEARANCE, 0, 0)):
        Box(OUTER_WIDTH - 2 * (WALL_THICKNESS + COVER_CLEARANCE),
            cover_height, COVER_THICKNESS, align=MIN_CORNER)
    with BuildSketch(Plane.XZ.offset(-TRACK_START)) as tracks:
        for x in holder_rail_centers:
            for side in (-1, 1):
                Polygon(
                    (x + side * TRACK_OUTER_HALF, 0.1),
                    (x + side * TRACK_INNER_HALF, 0.1),
                    (x + side * TRACK_INNER_HALF, 0),
                    (x + side * TRACK_MOUTH_HALF, -TRACK_DEPTH),
                    (x + side * TRACK_OUTER_HALF, -TRACK_DEPTH),
                    align=None,
                )
    extrude(tracks.sketch, amount=TRACK_END - TRACK_START, dir=(0, 1, 0))
    for x in holder_rail_centers:
        with BuildSketch(Plane.YZ.offset(x - TRACK_OUTER_HALF)) as stop:
            Polygon(
                (TRACK_START, 0.1), (track_stop_top, 0.1), (track_stop_top, 0),
                (track_stop_top - TRACK_DEPTH, -TRACK_DEPTH), (TRACK_START, -TRACK_DEPTH),
                align=None,
            )
        extrude(stop.sketch, amount=2 * TRACK_OUTER_HALF, dir=(1, 0, 0))

rear_cover = Pos(0, cover_height, COVER_THICKNESS) * Rot(X=180) * cover_part.part
rear_cover.label = "workshop_rear_cover"
installed_cover = Pos(0, cover_rear_y, BASE_THICKNESS) * Rot(X=90) * cover_part.part
installed_cover.color = Color(0.26, 0.31, 0.39)

with BuildPart() as holder_part:
    Box(HOLDER_WIDTH, HOLDER_DEPTH, HOLDER_HEIGHT, align=MIN_CORNER)
    with Locations((HOLDER_WALL, HOLDER_WALL, HOLDER_WALL)):
        Box(HOLDER_WIDTH - 2 * HOLDER_WALL, HOLDER_DEPTH - 2 * HOLDER_WALL, HOLDER_HEIGHT,
            align=MIN_CORNER, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(HOLDER_RAIL_START)) as rails:
        for center in holder_rail_centers:
            x = center - holder_x
            Polygon(
                (x - HOLDER_RAIL_ROOT_HALF, 0.1),
                (x - HOLDER_RAIL_ROOT_HALF, -HOLDER_RAIL_GAP),
                (x - HOLDER_RAIL_TIP_HALF, -HOLDER_RAIL_DEPTH),
                (x + HOLDER_RAIL_TIP_HALF, -HOLDER_RAIL_DEPTH),
                (x + HOLDER_RAIL_ROOT_HALF, -HOLDER_RAIL_GAP),
                (x + HOLDER_RAIL_ROOT_HALF, 0.1),
                align=None,
            )
    extrude(rails.sketch, amount=HOLDER_RAIL_END - HOLDER_RAIL_START)
    with BuildSketch(Plane.YZ.offset(-0.1)) as lead_in:
        Polygon(
            (0, HOLDER_RAIL_START - 0.1),
            (-HOLDER_RAIL_DEPTH - 0.1, HOLDER_RAIL_START - 0.1),
            (-HOLDER_RAIL_DEPTH - 0.1, HOLDER_RAIL_START + HOLDER_RAIL_DEPTH + 0.1),
            (0, HOLDER_RAIL_START),
            align=None,
        )
    extrude(lead_in.sketch, amount=HOLDER_WIDTH + 0.2, dir=(1, 0, 0), mode=Mode.SUBTRACT)

probe_holder = Pos(0, HOLDER_RAIL_DEPTH, 0) * holder_part.part
probe_holder.label = "workshop_probe_holder"
installed_holder = Pos(holder_x, cover_rear_y + holder_standoff,
                       BASE_THICKNESS + holder_lift) * holder_part.part
installed_holder.color = Color(0.29, 0.35, 0.43)

with BuildPart() as esp_proxy:
    Box(ESP_WIDTH, ESP_DEPTH, 1.6, align=MIN_CORNER)
    with Locations(*[(x, y, -0.1) for x, y in ESP_HOLES]):
        Cylinder(1.6, 1.8, align=CYLINDER_BASE, mode=Mode.SUBTRACT)
    with Locations((6.0, 5.0, 1.6), (6.0, ESP_DEPTH - 10.0, 1.6)):
        Box(54.0, 5.0, 8.4, align=MIN_CORNER)
esp_board = esp_location * esp_proxy.part
esp_board.label = "ESP32_breakout_right_DRAFT_mounts"
esp_board.color = Color(0.12, 0.52, 0.25)

# Illustrative installed module, with its USB end extended to the upper PCB edge.
with BuildPart() as esp_module_proxy:
    with Locations((0.0, (ESP_DEPTH - 28.51) / 2, 10.0)):
        Box(50.95, 28.51, 1.6, align=MIN_CORNER)
    with Locations((-2.0, ESP_DEPTH / 2 - 4.0, 11.6)):
        Box(8.0, 8.0, 3.0, align=MIN_CORNER)
esp_module = esp_location * esp_module_proxy.part
esp_module.label = "ESP32_module_USB_up_illustrative"
esp_module.color = Color(0.28, 0.28, 0.3)

with BuildPart() as uno_proxy:
    Box(UNO_WIDTH, UNO_DEPTH, 1.6, align=MIN_CORNER)
    with Locations(*[(x, y, -0.1) for x, y in UNO_HOLES]):
        Cylinder(1.6, 1.8, align=CYLINDER_BASE, mode=Mode.SUBTRACT)
    with Locations((3.0, 0.5, 1.6), (3.0, UNO_DEPTH - 3.0, 1.6)):
        Box(48.0, 2.5, 8.5, align=MIN_CORNER)
    with Locations((-2.0, 7.0, 1.6)):
        Box(10.0, 9.0, 3.0, align=MIN_CORNER)
uno_board = uno_location * uno_proxy.part
uno_board.label = "UNO_R4_USB_and_power_face_left"
uno_board.color = Color(0.12, 0.38, 0.66)

def preview_box(name, frame, origin, dimensions, rgb):
    shape = frame * Pos(*origin) * Box(*dimensions, align=MIN_CORNER)
    shape.label = name
    shape.color = Color(*rgb)
    return shape


# Simplified hardware envelopes and face details, excluded from the printable body.
white = (0.94, 0.92, 0.86)
dark = (0.13, 0.14, 0.16)
screen = (0.08, 0.21, 0.5)
tray_frame = Pos(pocket_x + POCKET_CLEARANCE, pocket_y + POCKET_CLEARANCE, BASE_THICKNESS)
hardware = [esp_board, esp_module, uno_board]
with BuildPart() as main_board_part:
    Box(BREADBOARD_WIDTH, BREADBOARD_DEPTH - 2 * RAIL_DEPTH, BREADBOARD_HEIGHT, align=MIN_CORNER)
    usable_depth = BREADBOARD_DEPTH - 2 * RAIL_DEPTH
    with Locations(*[(0, usable_depth * f - 1.5, BREADBOARD_HEIGHT - 2) for f in (1/6, 1/2, 5/6)]):
        Box(BREADBOARD_WIDTH, 3, 3, align=MIN_CORNER, mode=Mode.SUBTRACT)
main_board = tray_frame * Pos(0, RAIL_DEPTH, 0) * main_board_part.part
main_board.label = "Main_breadboard_assembly"
main_board.color = Color(*white)
hardware.append(main_board)
for name, y in (("front", 0), ("rear", BREADBOARD_DEPTH - RAIL_DEPTH)):
    hardware.append(preview_box(f"Power_rail_{name}", tray_frame, (0, y, 0),
                                (BREADBOARD_WIDTH, RAIL_DEPTH, BREADBOARD_HEIGHT), white))
    for offset, rgb in ((1.5, (0.8, 0.16, 0.12)), (8.5, (0.12, 0.38, 0.8))):
        hardware.append(preview_box(f"Power_rail_{name}_{offset}", tray_frame, (2, y + offset, BREADBOARD_HEIGHT),
                                    (BREADBOARD_WIDTH - 4, 0.8, 0.2), rgb))

with BuildPart() as right_board_part:
    Box(RIGHT_BOARD_WIDTH, RIGHT_BOARD_DEPTH, BREADBOARD_HEIGHT, align=MIN_CORNER)
    with Locations(((RIGHT_BOARD_WIDTH - 3) / 2, 0, BREADBOARD_HEIGHT - 2)):
        Box(3, RIGHT_BOARD_DEPTH, 3, align=MIN_CORNER, mode=Mode.SUBTRACT)
right_board = Pos(right_pocket_x + POCKET_CLEARANCE, right_board_y, BASE_THICKNESS) * right_board_part.part
right_board.label = "Right_breadboard_front_to_back_DRAFT"
right_board.color = Color(*white)
hardware.append(right_board)
hardware.append(preview_box(
    "Power_adapter_insertion_envelope", Pos(),
    (right_board.bounding_box().min.X, ramp_face_floor_y, BASE_THICKNESS),
    (RIGHT_BOARD_WIDTH, RIGHT_BOARD_INSERTION, BREADBOARD_HEIGHT), dark,
))

psu_frame = ramp_location * Pos(psu_body_x, psu_y, RAMP_THICKNESS)
meter_frame = ramp_location * Pos(meter_x, meter_y, RAMP_THICKNESS)
meter_body_thickness = METER_THICKNESS - 4.0
lcd_frame = lcd_location * Pos(lcd_board_x, lcd_board_y, board_plane_z)
hardware.extend([
    preview_box("SHNITPWR_PSU_DRAFT", psu_frame, (0, 0, 0), (PSU_BODY_WIDTH, PSU_LENGTH, PSU_HEIGHT), dark),
    preview_box("PSU_left_wing", psu_frame, (-PSU_WING_WIDTH, PSU_WING_INSET, 0),
                (PSU_WING_WIDTH, PSU_WING_LENGTH, 2), dark),
    preview_box("PSU_right_wing", psu_frame, (PSU_BODY_WIDTH, PSU_WING_INSET, 0),
                (PSU_WING_WIDTH, PSU_WING_LENGTH, 2), dark),
    preview_box("PSU_display", psu_frame, (82, 25, PSU_HEIGHT), (27, 13, 1), screen),
    preview_box("XL830L_meter_DRAFT", meter_frame, (0, 0, 0),
                (METER_WIDTH, METER_LENGTH, meter_body_thickness), (0.94, 0.44, 0.10)),
    preview_box("Meter_face", meter_frame, (4, 5, meter_body_thickness),
                (METER_WIDTH - 8, METER_LENGTH - 15, 1), dark),
    preview_box("Meter_display", meter_frame, (METER_WIDTH / 2 - 23, 110, meter_body_thickness + 1),
                (46, 18, 1), (0.28, 0.34, 0.24)),
    preview_box("LCD1602_PCB_DRAFT", lcd_frame, (0, 0, 0), (LCD_WIDTH, LCD_LENGTH, 1.6), (0.15, 0.55, 0.28)),
    preview_box("LCD1602_bezel", lcd_frame, (4, 4, 1.6), (72, 28, 5), dark),
    preview_box("LCD1602_display", lcd_frame, (8, 7, 6.6), (64, 22, 0.5), screen),
])
for name, frame, x, y, z, radius in (
    ("PSU_knob", psu_frame, 95, 12, PSU_HEIGHT, 7),
    ("Meter_dial", meter_frame, METER_WIDTH / 2, 53, meter_body_thickness + 1, 21),
    *[(f"Meter_jack_{x}", meter_frame, x, 12, meter_body_thickness + 1, 4) for x in (13, 32.5, 52)],
):
    control = frame * Pos(x, y, z) * Cylinder(radius, 3, align=CYLINDER_BASE)
    control.label = name
    control.color = Color(0.37, 0.38, 0.39)
    hardware.append(control)

layout_preview = Compound(children=[result, installed_cover, installed_holder, *hardware])
layout_preview.label = "workshop_layout_preview_not_for_printing"

if not result.is_valid or len(result.solids()) != 1:
    raise ValueError(
        f"Body must be one valid solid; valid={result.is_valid}, "
        f"solid_bounds={[(tuple(s.bounding_box().min), tuple(s.bounding_box().max)) for s in result.solids()]}"
    )
if abs(result.bounding_box().size.X - OUTER_WIDTH) >= 0.001:
    raise ValueError(f"Unexpected body width: {result.bounding_box().size.X}")
if abs(result.bounding_box().size.Y - (guide_outer_y - base_front_y)) >= 0.001:
    raise ValueError(f"Unexpected body depth: {result.bounding_box().size.Y}")
if pocket_width < BREADBOARD_WIDTH + 1.0 or pocket_depth < BREADBOARD_DEPTH + 1.0:
    raise ValueError("Breadboard pocket needs at least 0.5 mm clearance per side")
if uno_x < 0 or uno_x + UNO_WIDTH >= ESP_X or ESP_X + ESP_DEPTH >= meter_x:
    raise ValueError("Board layout overlaps or exceeds the ramp width")
if max(esp_y + ESP_WIDTH + 2, uno_y + UNO_DEPTH) >= psu_y - LEDGE_SETBACK:
    raise ValueError("Controller envelopes overlap the PSU mount")
if installed_holder.bounding_box().max.Z > ramp_top_z:
    raise ValueError("Installed probe holder extends above the ramp crest")

print(
    {
        "body_size_mm": tuple(round(v, 3) for v in result.bounding_box().size),
        "main_breadboard_pocket_mm": (pocket_width, pocket_depth),
        "right_breadboard_pocket_mm": (right_pocket_width, right_pocket_depth),
        "ramp_angle_degrees": RAMP_ANGLE,
        "ramp_surface_mm": (OUTER_WIDTH, ramp_length),
        "power_feed_width_mm": FEED_WIDTH,
        "right_board_insertion_mm": RIGHT_BOARD_INSERTION,
        "psu_screw_mounts_local_xy_UNVERIFIED": psu_mounts,
        "esp_mounts_local_xy_UNVERIFIED": esp_mounts,
        "uno_mounts_local_xy": uno_mounts,
        "board_gap_mm": ESP_X - uno_x - UNO_WIDTH,
        "port_directions": {"uno_usb_and_power": "left", "esp_usb": "upslope"},
    }
)
