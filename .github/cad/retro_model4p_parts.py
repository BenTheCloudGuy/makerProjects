"""Purpose: split, screw-fastened H2S enclosure parts. Tier: L0. Env: none."""

import csv
import json
from functools import lru_cache
from math import atan, cos, pi, sin, sqrt, tan

import manifold3d
import numpy as np
import trimesh
from build123d import (
    Align, Axis, Box, Circle, Compound, Cylinder, GeomType, Keep, Plane, Polygon, Pos,
    Rectangle, RegularPolygon, Rot, extrude, offset, split,
)
from PIL import Image, ImageColor
from scipy.spatial import ConvexHull

from render_retro import CREAM, DARK, OUTPUT, SOURCE, draw, export_3mf, label, load, world
from retro_model4p_concept import (
    BASE_HEIGHT, FACE, FACE_ANGLE, LCD_HEIGHT, LCD_WIDTH, ORIGINAL_WIDTH, WALL,
    WIDTH, bezel_return, case_cavity, case_geometry, case_skin, front_panels,
    rounded, upper_shell,
)


PARTS = SOURCE / "MODEL4P"
STEM = "retro-model4p-r3-assembled"
LAYOUT_STEM = "retro-model4p-r3-layout"
BUILD_VOLUME = np.array([340.0, 320.0, 340.0])
PRINT_ENVELOPE = BUILD_VOLUME - 2
BORE = 3.4
NUT_AF = 5.8
CENTER_BASE = (Align.CENTER, Align.CENTER, Align.MIN)
FASTENERS = []
KEYBOARD_WIDTH = 12.5 * 25.4
KEYBOARD_DEPTH = 4 * 25.4
KEYBOARD_X = -WIDTH / 2 + 20 + KEYBOARD_WIDTH / 2
KEYBOARD_Y = 6.0
KEYBOARD_CLEARANCE = 0.5
SEAT_Z = 4.2
CARTRIDGE_X = WIDTH / 2 - 25
CARTRIDGE_Y = -6.0
CARTRIDGE_SLOT_X = 22.0
CARTRIDGE_SLOT_Y = 84.0
REAR = Plane(
    origin=(0, 277.51 - tan(FACE_ANGLE) * (BASE_HEIGHT - 31), 31),
    x_dir=(-1, 0, 0), z_dir=(0, cos(FACE_ANGLE), -sin(FACE_ANGLE)),
)
PSU_WIDTH, PSU_DEPTH = 150.0, 130.0
PSU_X, PSU_Y, PSU_TOP = -95.0, 160.0, 12.0
FASCIA_Z = 7.455


def mesh_of(shape):
    vertices, triangles = shape.tessellate(0.08, 0.08)
    return trimesh.Trimesh(
        vertices=[tuple(vertex) for vertex in vertices], faces=triangles
    )


def boolean(meshes, operation):
    solids = [
        manifold3d.Manifold(manifold3d.Mesh64(
            np.ascontiguousarray(mesh.vertices, dtype=np.float64),
            np.ascontiguousarray(mesh.faces, dtype=np.uint64),
        ))
        for mesh in meshes
    ]
    result = manifold3d.Manifold.batch_boolean(solids, operation).to_mesh64()
    return trimesh.Trimesh(
        vertices=result.vert_properties[:, :3], faces=result.tri_verts
    )


def in_plane(mesh, plane):
    result = mesh.copy()
    matrix = np.eye(4)
    matrix[:3, :3] = np.column_stack((
        tuple(plane.x_dir), tuple(plane.y_dir), tuple(plane.z_dir)
    ))
    matrix[:3, 3] = tuple(plane.origin)
    result.apply_transform(matrix)
    return result


def rear_bay():
    backing = Pos(0, 0, -5) * rounded(318.4, 66.4, 8.2, 4.5)
    pocket = Pos(0, 0, -3.1) * rounded(312.4, 60.4, 5.2, 4.1)
    opening = Pos(0, 0, -6) * rounded(306, 54, 3, 8)
    return REAR.location * backing, REAR.location * (pocket + opening)


def keyboard_fascia():
    fascia = Pos(0, 4.35, FASCIA_Z) * rounded(373.4, 115.3, 4, 2)
    fascia -= Pos(KEYBOARD_X, KEYBOARD_Y, FASCIA_Z - 1) * rounded(
        KEYBOARD_WIDTH + 1, KEYBOARD_DEPTH + 1, 0.5, 4
    )
    fascia -= Pos(CARTRIDGE_X, CARTRIDGE_Y, FASCIA_Z - 1) * rounded(28.6, 90.6, 3.3, 4)
    return fascia


@lru_cache(maxsize=1)
def original_speaker_baffle():
    mesh = world(load("upper-body-tr"))
    candidates = [
        i for i, normal in enumerate(mesh.facets_normal)
        if normal[0] > 0.9 and abs(normal[1]) < 0.05
    ]
    facet = max(candidates, key=lambda i: mesh.facets_area[i])
    normal = mesh.facets_normal[facet]
    u = np.array([0.0, 1.0, 0.0])
    v = np.cross(normal, u)
    origin = mesh.triangles[mesh.facets[facet][0], 0]
    mesh.vertices = (mesh.vertices - origin) @ np.stack((u, v, normal)).T
    mesh.vertices[abs(mesh.vertices[:, 2]) < 0.0001, 2] = 0
    section = mesh.section(plane_origin=(0, 0, -0.5), plane_normal=(0, 0, 1))
    if section is None:
        raise RuntimeError("The original DEC speaker grille could not be located")
    slots = []
    for entity in section.entities:
        points = section.vertices[entity.points, :2]
        lo, hi = points.min(axis=0), points.max(axis=0)
        if 50 < hi[0] - lo[0] < 80 and hi[1] - lo[1] < 6:
            slots.append(points)
    if len(slots) != 11:
        raise RuntimeError(f"Expected 11 original DEC grille slots, found {len(slots)}")
    points = np.concatenate(slots)
    center = (points.min(axis=0) + points.max(axis=0)) / 2
    mesh.apply_translation([-center[0], -center[1], 0])
    clip = trimesh.creation.box(extents=[90, 90, 25.1])
    clip.apply_translation([0, 0, -12.45])
    mesh = boolean([mesh, clip], manifold3d.OpType.Intersect)
    bore_section = mesh.section(plane_origin=(0, 0, -8), plane_normal=(0, 0, 1))
    if bore_section is None:
        raise RuntimeError("The original speaker mounting bores could not be located")
    centers = []
    for entity in bore_section.entities:
        points = bore_section.vertices[entity.points, :2]
        lo, hi = points.min(axis=0), points.max(axis=0)
        if np.all(abs(hi - lo - 4.8) < 0.05):
            centers.append((lo + hi) / 2)
    if len(centers) != 4:
        raise RuntimeError(f"Expected four original speaker mounts, found {len(centers)}")
    masks = []
    for u_center, v_center in centers:
        mask = trimesh.creation.box(extents=[20, 20, 25.1])
        mask.apply_translation([u_center, v_center, -12.45])
        masks.append(mask)
    mounts = boolean([
        mesh, boolean(masks, manifold3d.OpType.Add)
    ], manifold3d.OpType.Intersect)
    contours = []
    for points in slots:
        points = points - center
        area = np.sum(points[:-1, 0] * points[1:, 1] - points[1:, 0] * points[:-1, 1])
        contours.append(points if area > 0 else points[::-1])
    data = manifold3d.CrossSection(contours).extrude(4.5).translate((0, 0, -4)).to_mesh64()
    vents = trimesh.Trimesh(vertices=data.vert_properties[:, :3], faces=data.tri_verts)
    carrier = trimesh.creation.box(extents=[90, 90, 3.5])
    carrier.apply_translation([0, 0, -1.75])
    carrier = boolean([carrier, vents], manifold3d.OpType.Subtract)
    return boolean([carrier, mounts], manifold3d.OpType.Add)


def add_speaker_baffle(mesh, left):
    plane = Plane(
        origin=(-WIDTH / 2 if left else WIDTH / 2, 210, 145.2),
        x_dir=(0, -1 if left else 1, 0),
        z_dir=(-1 if left else 1, 0, 0),
    )
    patch = in_plane(original_speaker_baffle(), plane)
    outer, _, _ = case_geometry()
    patch = boolean([patch, mesh_of(outer)], manifold3d.OpType.Intersect)
    opening = mesh_of(plane.location * Pos(0, 0, -5) * Box(
        86, 86, 6, align=CENTER_BASE
    ))
    result = boolean([
        boolean([mesh, opening], manifold3d.OpType.Subtract), patch
    ], manifold3d.OpType.Add)
    # Collapse coplanar carrier fragments before float32 STL serialization.
    solid = manifold3d.Manifold(manifold3d.Mesh64(
        np.ascontiguousarray(result.vertices, dtype=np.float64),
        np.ascontiguousarray(result.faces, dtype=np.uint64),
    ))
    data = solid.as_original().with_precision(1e-7).remove_degenerates().to_mesh64()
    return trimesh.Trimesh(vertices=data.vert_properties[:, :3], faces=data.tri_verts)


@lru_cache(maxsize=1)
def keystone_cell():
    mesh = trimesh.load_mesh(SOURCE / "3-Key-Jack.stl")
    center_x = (-19.751 - 4.746) / 2
    clip = trimesh.creation.box(extents=[22.55, 20, 40])
    clip.apply_translation([center_x, 56, 20])
    mesh = boolean([mesh, clip], manifold3d.OpType.Intersect)
    front = mesh.bounds[0, 1]
    vertices = mesh.vertices.copy()
    mesh.vertices = np.column_stack((
        vertices[:, 0] - center_x, vertices[:, 2] - 22.851,
        front - vertices[:, 1],
    ))
    return mesh


def iec_cutout():
    mesh = world(load("backplate-power"))
    vertices = mesh.vertices.copy()
    mesh.vertices = np.column_stack((
        80 - vertices[:, 0], vertices[:, 2] - 28.5, vertices[:, 1] - 253.7
    ))
    section = mesh.section(plane_origin=(0, 0, -1), plane_normal=(0, 0, 1))
    if section is None:
        raise RuntimeError("The original DEC IEC aperture could not be located")
    contours = []
    center = None
    for entity in section.entities:
        points = section.vertices[entity.points, :2]
        lo, hi = points.min(axis=0), points.max(axis=0)
        size = hi - lo
        is_aperture = abs(size[0] - 27.7) < 0.1 and abs(size[1] - 19.9) < 0.1
        is_mount = np.all(abs(size - 4.3) < 0.1)
        if not (is_aperture or is_mount):
            continue
        if is_aperture:
            center = (lo + hi) / 2
        area = np.sum(points[:-1, 0] * points[1:, 1] - points[1:, 0] * points[:-1, 1])
        contours.append(points if area > 0 else points[::-1])
    if center is None or len(contours) != 3:
        raise RuntimeError("Expected the IEC opening and its two original mounting holes")
    data = manifold3d.CrossSection(contours).extrude(4).translate(
        (-45 - center[0], -center[1], -3.5)
    ).to_mesh64()
    return trimesh.Trimesh(vertices=data.vert_properties[:, :3], faces=data.tri_verts)


def combined_rear_plate():
    plate = mesh_of(Pos(0, 0, -3) * rounded(312, 60, 5, 3))
    cell = keystone_cell()
    for x in (-132, -104):
        insert = cell.copy()
        insert.apply_translation([x, 0, 0])
        relief = trimesh.creation.box(extents=[22.55, 32, 10])
        relief.apply_translation([x, -2.8, -5.6])
        relief = boolean([relief, insert], manifold3d.OpType.Subtract)
        plate = boolean([plate, relief], manifold3d.OpType.Subtract)
        plate = boolean([plate, insert], manifold3d.OpType.Add)
        throat = mesh_of(Pos(x, 0, -3.5) * Box(15.005, 16.5, 4, align=CENTER_BASE))
        plate = boolean([plate, throat], manifold3d.OpType.Subtract)
    plate = boolean([plate, iec_cutout()], manifold3d.OpType.Subtract)
    return in_plane(plate, REAR)


def keyboard_seat():
    width = KEYBOARD_WIDTH + 2 * KEYBOARD_CLEARANCE
    depth = KEYBOARD_DEPTH + 2 * KEYBOARD_CLEARANCE
    rim = rounded(width + 8, depth + 8, 4, 4.455)
    rim -= Pos(0, 0, -1) * rounded(width, depth, 0.5, 7)
    floor = rounded(width + 1, depth + 1, 0.5, SEAT_Z - 3)
    return Pos(KEYBOARD_X, KEYBOARD_Y, 3) * (rim + floor)


def cartridge_well():
    wall = rounded(28, 90, 3, 25)
    wall -= Pos(0, 0, -1) * rounded(CARTRIDGE_SLOT_X, CARTRIDGE_SLOT_Y, 1, 27)
    floor = rounded(CARTRIDGE_SLOT_X + 1, CARTRIDGE_SLOT_Y + 1, 1, SEAT_Z - 3)
    return Pos(CARTRIDGE_X, CARTRIDGE_Y, 3) * (wall + floor)


def side_mount_plane(sign, y):
    return Plane(
        origin=(sign * WIDTH / 2, y, BASE_HEIGHT + 10),
        x_dir=(0, -sign, 0), z_dir=(-sign, 0, 0),
    )


def case_mounts():
    mounts = [
        (f"side-{sign}-{y}", side_mount_plane(sign, y))
        for sign in (-1, 1) for y in (105, 240)
    ]
    angle = atan((277.51 - 260.7) / (251.27 - BASE_HEIGHT))
    y = 277.51 - tan(angle) * 10
    for x in (-151.25, -63.75, 63.75, 151.25):
        mounts.append((f"rear-{x}", Plane(
            origin=(x, y, BASE_HEIGHT + 10),
            x_dir=(1, 0, 0), z_dir=(0, -cos(angle), -sin(angle)),
        )))
    return mounts


def teardrop_bore(radius, length):
    corner = radius / sqrt(2)
    profile = Circle(radius) + Polygon(
        (-corner, corner), (0, radius * sqrt(2)), (corner, corner), align=None
    )
    return extrude(profile, amount=length)


def rounded_tower(plane, lower_envelope, upper_clearance):
    footprint = (
        Rectangle(18, 7, align=(Align.CENTER, Align.MIN))
        + Pos(0, 7) * Circle(9)
    )
    footprint &= Pos(0, 8) * Rectangle(18, 16)
    vertical = Plane(origin=(0, -42, 2.2), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    tower = extrude(vertical * footprint, amount=48, dir=(0, 1, 0))
    cap = (
        Pos(0, -42) * Rectangle(18, 39, align=(Align.CENTER, Align.MIN))
        + Pos(0, -3) * Circle(9)
    )
    tower &= extrude(cap, amount=24)
    ramp = Plane(origin=(-12, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    tower &= ramp.location * extrude(
        Polygon((-42, 0), (16, 0), (16, 24), (6, 24), align=None), amount=24
    )
    tower = plane.location * tower
    lower = split(tower, bisect_by=Plane.XY.offset(BASE_HEIGHT), keep=Keep.BOTTOM)
    upper = split(tower, bisect_by=Plane.XY.offset(BASE_HEIGHT), keep=Keep.TOP)
    return (lower & lower_envelope) + (upper & upper_clearance)


def axial_joint(height):
    block = Pos(0, 0, -0.6) * Box(24, 18, height + 0.6, align=CENTER_BASE)
    bore = Pos(-14, 0, height / 2) * Rot(0, 90, 0) * Cylinder(
        BORE / 2, 28, align=CENTER_BASE
    )
    head = Pos(-12.1, 0, height / 2) * Rot(0, 90, 0) * Cylinder(
        3.1, 3.2, align=CENTER_BASE
    )
    nut = Pos(8.9, 0, height / 2) * Rot(0, 90, 0) * extrude(
        RegularPolygon(NUT_AF / sqrt(3), 6), amount=3.2
    )
    return block, bore + head + nut


def inner_plane(face, y=None, z=None):
    normal = face.normal_at()
    center = face.center()
    if y is not None:
        z = center.Z - normal.Y * (y - center.Y) / normal.Z
    elif z is not None:
        y = center.Y - normal.Z * (z - center.Z) / normal.Y
    else:
        raise ValueError("A joint needs a roof Y or rear-wall Z coordinate")
    return Plane(origin=(0, y, z), x_dir=(1, 0, 0), z_dir=normal)


def panel_mounts(shell):
    panels = {}
    for name, (shape, x) in front_panels().items():
        if name == "centered-lcd-bezel":
            for dx in (-99, 99):
                for height in (-69, 69):
                    local = Pos(dx, height, 0)
                    placement = FACE.location * local
                    post = Pos(0, 0, -6.5) * Cylinder(4, 7, align=CENTER_BASE)
                    blind_bore = Pos(0, 0, -6.6) * Cylinder(
                        BORE / 2, 5.1, align=CENTER_BASE
                    )
                    nut = Pos(0, 0, -3.3) * extrude(
                        RegularPolygon(NUT_AF / sqrt(3), 6), amount=3.1
                    )
                    loading_slot = Pos(0, 0, -3.3) * Box(
                        5, NUT_AF, 3.1, align=(Align.MIN, Align.CENTER, Align.MIN)
                    )
                    shape += local * (post - blind_bore - nut - loading_slot)
                    boss = Pos(0, 0, -8.5) * Cylinder(5.5, 6, align=CENTER_BASE)
                    shell += placement * boss
                    socket = Pos(0, 0, -6.5) * Cylinder(4.2, 7.5, align=CENTER_BASE)
                    rear_bore = Pos(0, 0, -9) * Cylinder(
                        BORE / 2, 3, align=CENTER_BASE
                    )
                    shell -= placement * (socket + rear_bore)
                    FASTENERS.append({
                        "joint": name, "screw": "M3 x 8 socket head", "nut": "M3 hex",
                        "position_mm": list(FACE.from_local_coords((dx, height, -8.5))),
                        "access": "From inside the case into blind bezel posts",
                        "nut_loading": "Side-load the bezel-post nuts before fitting the bezel",
                    })
        depth = 0 if name == "centered-lcd-bezel" else -5
        panels[name] = FACE.location * Pos(x, 0, depth) * shape
    shell -= FACE.location * bezel_return(clearance=0.25)
    return shell, panels


def upper_parts():
    shell = upper_shell()
    planes = list(shell.faces().filter_by(GeomType.PLANE))
    roof = max(
        (face for face in planes
         if face.normal_at().Z < -0.9 and face.center().Z > 240),
        key=lambda face: face.area,
    )
    rear = max(
        (face for face in planes
         if face.normal_at().Y < -0.9 and face.center().Y > 240),
        key=lambda face: face.area,
    )
    joints = [
        ("roof-front", inner_plane(roof, y=135)),
        ("roof-rear", inner_plane(roof, y=215)),
        ("rear-low", inner_plane(rear, z=140)),
        ("rear-high", inner_plane(rear, z=220)),
        ("front-low", Plane(
            origin=FACE.from_local_coords((0, -80, -WALL)),
            x_dir=(1, 0, 0), z_dir=-FACE.z_dir,
        )),
    ]
    block, cut = axial_joint(11)
    for name, plane in joints:
        shell += plane.location * block
        shell -= plane.location * cut
        FASTENERS.append({
            "joint": "upper-center-" + name,
            "screw": "M3 x 25 socket head", "nut": "M3 hex",
            "position_mm": list(plane.from_local_coords((0, 0, 5.5))),
        })
    for name, plane in case_mounts():
        bore = Pos(0, 0, -1) * teardrop_bore(BORE / 2, 6)
        head = Cylinder(3.1, 1, align=CENTER_BASE)
        shell -= plane.location * (bore + head)
        FASTENERS.append({
            "joint": "upper-to-lower-" + name,
            "screw": "M3 x 20 socket head", "nut": "M3 hex",
            "position_mm": list(plane.origin),
            "access": "From the outside into an integral rounded base tower",
        })
    shell, panels = panel_mounts(shell)
    parts = {}
    for name, keep in (("upper-body-left", Keep.BOTTOM), ("upper-body-right", Keep.TOP)):
        shape = split(shell, bisect_by=Plane.YZ, keep=keep)
        if not shape.is_valid or len(shape.solids()) != 1:
            raise RuntimeError(f"{name}: split did not produce one valid solid")
        parts[name] = (add_speaker_baffle(mesh_of(shape), name.endswith("left")), CREAM)
    parts.update({name: (mesh_of(shape), DARK) for name, shape in panels.items()})
    print("Constructed split upper shell and removable panels", flush=True)
    return parts


def lower_parts():
    outer, _, _ = case_geometry()
    lower_envelope = split(outer, bisect_by=Plane.XY.offset(BASE_HEIGHT), keep=Keep.BOTTOM)
    lower_skin = split(case_skin(), bisect_by=Plane.XY.offset(BASE_HEIGHT), keep=Keep.BOTTOM)
    backing, rear_opening = rear_bay()
    lower_skin += backing & lower_envelope
    lower_skin -= rear_opening
    envelope_mesh = mesh_of(lower_envelope)
    skin_mesh = mesh_of(lower_skin)
    upper_clearance = case_cavity(clearance=0.2)
    source = trimesh.load_mesh(SOURCE / "LARGE_PRINTER/lower-body-complete.stl")
    source.vertices[:, 0] = (source.vertices[:, 0] - 177.5) * WIDTH / ORIGINAL_WIDTH
    source.vertices[:, 1] -= 56.725
    section = envelope_mesh.section(plane_origin=(0, 0, 3), plane_normal=(0, 0, 1))
    if section is None:
        raise RuntimeError("The base floor contour could not be located")
    hull = ConvexHull(section.vertices[:, :2])
    outline = Polygon(
        *(tuple(point) for point in section.vertices[hull.vertices, :2]), align=None
    )
    feature_limit = mesh_of(extrude(
        offset(outline, amount=-0.5), amount=120, dir=(0, 0, 1)
    ))
    halves = source.split(only_watertight=False)
    if len(halves) != 2:
        raise RuntimeError("The original lower-body STL no longer contains two halves")
    result = {}
    block, cut = axial_joint(8.5)
    floor_z = 3.455
    positions = (80, 125, 220)
    seat = mesh_of(keyboard_seat())
    well = boolean([mesh_of(cartridge_well()), feature_limit], manifold3d.OpType.Intersect)
    seat = boolean([seat, feature_limit], manifold3d.OpType.Intersect)
    if not len(well.faces) or not len(seat.faces):
        raise RuntimeError("The tray boundary removed the cartridge well or keyboard seat")
    floor_skim = Pos(0, 95, 3) * Box(WIDTH - 6, 290, 0.6, align=CENTER_BASE)
    skim = boolean([mesh_of(floor_skim), envelope_mesh], manifold3d.OpType.Intersect)
    rear_legacy_cut = mesh_of(Pos(0, 270, -1) * Box(318, 60, 66, align=CENTER_BASE))
    keyboard_legacy_cut = mesh_of(
        Pos(0, -25, 3.3) * Box(1000, 200, 36.7, align=CENTER_BASE)
    )
    psu_legacy_cut = mesh_of(
        Pos(PSU_X, PSU_Y, 3.3) * Box(PSU_WIDTH + 8, PSU_DEPTH + 8, 46.7,
                                  align=CENTER_BASE)
    )
    psu_pad = mesh_of(Pos(PSU_X, PSU_Y, 3) * rounded(
        PSU_WIDTH, PSU_DEPTH, 4, PSU_TOP - 3
    ))
    shelf = Pos(0, 4.35, FASCIA_Z - 2) * (
        rounded(374.6, 115.9, 4.3, 2)
        - Pos(0, 0, -1) * rounded(368.6, 109.9, 1.3, 4)
    )
    shelf_mesh = boolean([mesh_of(shelf), feature_limit], manifold3d.OpType.Intersect)
    centre_plane = Plane(origin=(-30, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    centre_clearance = mesh_of(centre_plane.location * extrude(Polygon(
        (255, 3.6), (259.59 + tan(FACE_ANGLE) * 3.6, 3.6),
        (259.59 + tan(FACE_ANGLE) * BASE_HEIGHT, BASE_HEIGHT),
        (255, BASE_HEIGHT), align=None,
    ), amount=60))
    old_rear_mounts = [
        mesh_of(Pos(x, 260, 60) * Box(22, 60, 30, align=CENTER_BASE))
        for x in (-151.25, -63.75, 63.75, 151.25)
    ]
    keyboard_cut = mesh_of(
        Pos(KEYBOARD_X, KEYBOARD_Y, 3.3) * Box(
            KEYBOARD_WIDTH + 2 * KEYBOARD_CLEARANCE,
            KEYBOARD_DEPTH + 2 * KEYBOARD_CLEARANCE, 22.7, align=CENTER_BASE
        )
    )
    cartridge_cut = mesh_of(
        Pos(CARTRIDGE_X, CARTRIDGE_Y, 3.3)
        * rounded(CARTRIDGE_SLOT_X, CARTRIDGE_SLOT_Y, 1, 105)
    )
    for y in positions:
        FASTENERS.append({
            "joint": "lower-center", "screw": "M3 x 25 socket head",
            "nut": "M3 hex", "position_mm": [0, y, floor_z + 4.25],
        })
    for half in halves:
        left = half.centroid[0] < 0
        name = "lower-body-" + ("left" if left else "right")
        half = boolean([half, envelope_mesh], manifold3d.OpType.Intersect)
        half = boolean([
            half, centre_clearance, rear_legacy_cut, keyboard_legacy_cut,
            psu_legacy_cut, *old_rear_mounts,
        ], manifold3d.OpType.Subtract)
        half = boolean([half, keyboard_cut], manifold3d.OpType.Subtract)
        if not left:
            half = boolean([half, cartridge_cut], manifold3d.OpType.Subtract)
        additions = []
        cuts = [mesh_of(rear_opening)]
        half_space = trimesh.creation.box(extents=[500, 1000, 1000])
        half_space.apply_translation([-250 if left else 250, 0, 0])
        additions.append(boolean([seat, half_space], manifold3d.OpType.Intersect))
        additions.append(boolean([skin_mesh, half_space], manifold3d.OpType.Intersect))
        additions.append(boolean([skim, half_space], manifold3d.OpType.Intersect))
        additions.append(boolean([shelf_mesh, half_space], manifold3d.OpType.Intersect))
        if left:
            additions.append(psu_pad)
        if not left:
            additions.append(well)
        half_block = split(
            block, bisect_by=Plane.YZ, keep=Keep.BOTTOM if left else Keep.TOP
        )
        for y in positions:
            placement = Pos(0, y, floor_z)
            additions.append(mesh_of(placement * half_block))
            cuts.append(mesh_of(placement * cut))
        for _, plane in case_mounts():
            if (plane.origin.X < 0) != left:
                continue
            additions.append(mesh_of(rounded_tower(plane, lower_envelope, upper_clearance)))
            bore = Pos(0, 0, -1) * teardrop_bore(BORE / 2, 24)
            nut = Pos(0, 0, 14.1) * Rot(0, 0, 30) * extrude(
                RegularPolygon(NUT_AF / sqrt(3), 6), amount=4.4
            )
            cuts.append(mesh_of(plane.location * (bore + nut)))
        combined = boolean([half, *additions], manifold3d.OpType.Add)
        combined = boolean([combined, *cuts], manifold3d.OpType.Subtract)
        if not combined.is_watertight or combined.body_count != 1:
            raise RuntimeError(f"{name}: joint modification did not leave one watertight body")
        result[name] = (combined, CREAM)
        print("Modified", name, "with flush seam and outside-access mounting towers", flush=True)
    return result


def print_pose(name, source):
    mesh = source.copy()
    rotation = np.eye(4)
    if name.startswith("upper-body-"):
        rotation = trimesh.transformations.rotation_matrix(
            -pi / 2 if name.endswith("left") else pi / 2, [0, 1, 0]
        )
    elif name.startswith("lower-body-"):
        rotation = trimesh.transformations.rotation_matrix(pi / 2, [0, 0, 1])
    elif name in front_panels_names():
        rotation[:3, :3] = np.stack(
            (tuple(FACE.x_dir), tuple(FACE.y_dir), tuple(FACE.z_dir))
        )
        if name == "centered-lcd-bezel":
            rotation = trimesh.transformations.rotation_matrix(pi, [1, 0, 0]) @ rotation
    elif name == "backplate-combined":
        rotation[:3, :3] = np.stack((
            tuple(REAR.x_dir), tuple(REAR.y_dir), tuple(REAR.z_dir)
        ))
        rotation = trimesh.transformations.rotation_matrix(pi, [1, 0, 0]) @ rotation
    mesh.apply_transform(rotation)
    low, high = mesh.bounds
    mesh.apply_translation([
        170 - (low[0] + high[0]) / 2, 160 - (low[1] + high[1]) / 2, -low[2]
    ])
    if np.any(mesh.extents > PRINT_ENVELOPE):
        raise RuntimeError(f"{name}: {mesh.extents} exceeds the H2S envelope with margin")
    return mesh


def front_panels_names():
    return {"centered-lcd-bezel", "left-control-panel", "right-dual-drive-panel"}


def layout_references():
    references = {
        "REFERENCE-keyboard-outline-measured-height-illustrative": (
            mesh_of(Pos(KEYBOARD_X, KEYBOARD_Y, SEAT_Z)
                    * rounded(KEYBOARD_WIDTH, KEYBOARD_DEPTH, 1, 1.6)),
            "#c6c6b8",
        ),
        "REFERENCE-cartridge-envelope-not-a-print-part": (
            mesh_of(Pos(CARTRIDGE_X, CARTRIDGE_Y, SEAT_Z)
                    * Box(20, 82, 98, align=CENTER_BASE)),
            "#252a2c",
        ),
    }
    rows = [
        [1.25, 1.25, 1.25, 6.25, 1, 1, 1, 1, 1, 1],
        [2.25, *([1] * 10), 1.75, 1, 1],
        [1.75, *([1] * 11), 2.25, 1],
        [1.5, *([1] * 12), 1.5, 1],
        [*([1] * 13), 2, 1],
    ]
    keys = {"#dfd6bf": [], "#252a2c": []}
    for row, widths in enumerate(rows):
        x = KEYBOARD_X - 16 * 19.05 / 2
        y = KEYBOARD_Y + (row - 2) * 19.05
        for column, units in enumerate(widths):
            dark = (
                (row == 0 and column in (0, 1, 2, 4, 5, 6))
                or (row in (1, 2, 3) and column in (0, len(widths) - 1))
                or (row == 1 and column == 11)
                or (row == 4 and column in (5, 6, 7, 8, 13, 14))
            )
            color = "#252a2c" if dark else "#dfd6bf"
            keys[color].append(
                Pos(x + units * 19.05 / 2, y, SEAT_Z + 1.6)
                * rounded(units * 19.05 - 1.6, 17.45, 1.2, 12)
            )
            x += units * 19.05
    for index, (color, shapes) in enumerate(keys.items()):
        references[f"REFERENCE-keycaps-illustrative-{index}"] = (
            mesh_of(Compound(children=shapes)), color
        )
    return references


def main():
    FASTENERS.clear()
    assembly = lower_parts()
    assembly.update(upper_parts())
    assembly["backplate-combined"] = (combined_rear_plate(), CREAM)
    fascia = keyboard_fascia()
    for name, keep in (("keyboard-fascia-left", Keep.BOTTOM), ("keyboard-fascia-right", Keep.TOP)):
        assembly[name] = (
            mesh_of(split(fascia, bisect_by=Plane.YZ, keep=keep)), CREAM
        )
    PARTS.mkdir(exist_ok=True)
    rows = []
    for name, (mesh, color) in assembly.items():
        if not mesh.is_watertight or mesh.body_count != 1:
            raise RuntimeError(f"{name}: a printable part must be one watertight body")
        posed = print_pose(name, mesh)
        path = PARTS / f"{name}.stl"
        posed.export(path)
        stored = trimesh.load_mesh(path)
        if not stored.is_watertight or stored.body_count != 1:
            raise RuntimeError(f"{name}: the exported STL is not one watertight body")
        if np.any(stored.bounds[0] < -0.001) or np.any(stored.bounds[1] > BUILD_VOLUME + 0.001):
            raise RuntimeError(f"{name}: the exported STL exceeds the physical build volume")
        rows.append({
            "part": name, "quantity": 1,
            "print_x_mm": round(float(stored.extents[0]), 3),
            "print_y_mm": round(float(stored.extents[1]), 3),
            "print_z_mm": round(float(stored.extents[2]), 3),
            "watertight": bool(stored.is_watertight),
            "connected_bodies": int(stored.body_count),
            "material_color": color,
        })
        print("Exported H2S part", name, stored.extents.round(2).tolist(), flush=True)
    export_3mf(assembly, OUTPUT / f"{STEM}.3mf")
    scene = trimesh.Scene()
    for name, (mesh, color) in assembly.items():
        mesh.visual.face_colors = [*ImageColor.getrgb(color), 255]
        scene.add_geometry(mesh, node_name=name, geom_name=name)
    scene.units = "mm"
    scene.export(OUTPUT / f"{STEM}.glb")
    for suffix, elevation, azimuth in (
        ("", 22, -65), ("-front", 10, -90), ("-right", 25, -25),
        ("-rear", 25, 115), ("-top", 70, -65), ("-underside", -35, -65),
    ):
        image = Image.new("RGB", (1920, 1600), "#edf0f2")
        image.paste(draw(list(assembly.values()), 1800, 1320, elevation, azimuth),
                    (60, 130))
        label(image, (960, 45), "Retro computer | assembled printable enclosure parts", 32)
        label(image, (960, 1510),
              "Separate H2S-sized STLs | screw-fastened sections | hardware not included", 22)
        image.save(OUTPUT / f"{STEM}{suffix}.png")
        print("Rendered enclosure", suffix or "perspective", flush=True)
    exploded = []
    for name, (mesh, color) in assembly.items():
        part = mesh.copy()
        if name.startswith("upper-body-"):
            delta = [-55 if name.endswith("left") else 55, 0, 110]
        elif name.startswith("lower-body-"):
            delta = [-28 if name.endswith("left") else 28, 0, 0]
        elif name == "centered-lcd-bezel":
            delta = [0, -110, 40]
        elif name == "left-control-panel":
            delta = [-40, -110, 40]
        elif name == "right-dual-drive-panel":
            delta = [40, -110, 40]
        elif name.startswith("keyboard-fascia-"):
            delta = [-28 if name.endswith("left") else 28, -10, 55]
        else:
            delta = [0, 95, 0]
        part.apply_translation(delta)
        exploded.append((part, color))
    image = Image.new("RGB", (1920, 1600), "#edf0f2")
    image.paste(draw(exploded, 1800, 1320, 28, -65), (60, 130))
    label(image, (960, 45), "Retro computer | exploded enclosure parts", 34)
    label(image, (960, 1510),
          "Rear-fastened bezel | glue-on side covers | removable case sections", 22)
    image.save(OUTPUT / f"{STEM}-exploded.png")
    layout = {**assembly, **layout_references()}
    export_3mf(layout, OUTPUT / f"{LAYOUT_STEM}.3mf")
    for suffix, elevation, azimuth in (("", 24, -65), ("-top", 70, -65)):
        image = Image.new("RGB", (1920, 1600), "#edf0f2")
        image.paste(draw(list(layout.values()), 1800, 1320, elevation, azimuth),
                    (60, 130))
        label(image, (960, 45), "Retro computer | left keyboard and sideways cartridge", 30)
        label(image, (960, 1510),
              "Keyboard footprint measured; key height illustrative | cartridge envelope only", 21)
        image.save(OUTPUT / f"{LAYOUT_STEM}{suffix}.png")
    manifest = {
        "status": "Printable enclosure prototype; physical fit and slicing are unverified",
        "printer": "Bambu Lab H2S", "build_volume_mm": BUILD_VOLUME.tolist(),
        "specification": "https://bambulab.com/en-us/h2s/tech-specs",
        "assembly_width_mm": WIDTH, "lcd_active_area_mm": [LCD_WIDTH, LCD_HEIGHT],
        "parts": rows, "fasteners": FASTENERS,
        "rear_port_bay": {
            "plate_width_height_thickness_mm": [312, 60, 3],
            "openings": ["two keystones", "IEC inlet and its original mounting holes"],
            "keystone_source": "STL/3-Key-Jack.stl; original socket frame copied without scaling",
            "iec_source": "STL/backplate-power_PCBWay Community.stl; original aperture and mount spacing",
            "attachment": "One flush glue-in plate; no divider, plate screw tabs or Raspberry Pi openings",
            "adhesive_gap_mm": 0.1,
        },
        "speakers": {
            "source": "STL/upper-body-tr_PCBWay Community.stl",
            "method": "Original four-mount solids and 11 grille contours rigidly aligned on flat carriers",
            "grille_slots_per_side": 11,
            "reference": "https://decmini.tin.cat/build/guide/",
            "fit": "Original 65 mm speaker design; actual speaker fit remains unverified",
        },
        "psu_platform": {
            "width_depth_mm": [PSU_WIDTH, PSU_DEPTH],
            "center_xy_mm": [PSU_X, PSU_Y],
            "top_z_mm": PSU_TOP,
            "attachment": "Integral flat pad; no hardware-specific holes",
        },
        "keyboard": {
            "insert_mm": [KEYBOARD_WIDTH, KEYBOARD_DEPTH],
            "source": "User measured 12.5 x 4 inches",
            "center_xy_mm": [KEYBOARD_X, KEYBOARD_Y],
            "seat_opening_mm": [
                KEYBOARD_WIDTH + 2 * KEYBOARD_CLEARANCE,
                KEYBOARD_DEPTH + 2 * KEYBOARD_CLEARANCE,
            ],
            "clearance_per_side_mm": KEYBOARD_CLEARANCE,
            "seat_floor_z_mm": SEAT_Z,
            "fascia": "Two separate removable drop-in trim pieces on a perimeter ledge",
            "fascia_bottom_z_mm": FASCIA_Z,
            "status": "Shallow locating pocket; PCB underside, depth and retention are unverified",
        },
        "cartridge": {
            "orientation": "Upright, label faces sideways, slot runs front-to-back",
            "planning_envelope_width_height_thickness_mm": [82, 98, 20],
            "source": "https://nfggames.com/forum2/index.php?topic=1266.0",
            "source_measurement_height_width_thickness_mm": [97, 81, 20],
            "center_xy_mm": [CARTRIDGE_X, CARTRIDGE_Y],
            "slot_world_x_y_mm": [CARTRIDGE_SLOT_X, CARTRIDGE_SLOT_Y],
            "well_top_z_mm": 28,
            "well_floor_z_mm": SEAT_Z,
            "status": "Planning envelope with allowance; not a universal cartridge standard",
            "rfid": "No electrical connector; cartridge shell, tag and reader mounts are future work",
        },
        "joint_design": {
            "clearance_bore_mm": BORE, "nut_pocket_across_flats_mm": NUT_AF,
            "center_joint_screw_head_counterbore_mm": 6.2,
            "upper_lower_access": "Eight outside screws: four side and four rear; no underside service holes",
            "upper_lower_towers": "Rounded D-profile towers integral with the base",
            "tower_support": "2:1 rise-to-inward ramp, rounded cap, teardrop bore and point-up hex pocket",
            "mating_edge": "Upper and base split from one continuous outer profile at Z=81.43 mm",
            "tray_feature_boundary": "Clipped 0.5 mm inside the shared case floor outline at Z=3 mm",
            "case_seam": "Separate printable halves; legacy raised rear center web removed",
            "bezel": "Rounded inward return, 12 mm overall depth; 9-inch active opening retained",
            "screen_bezel_mount": "Four rear-access M3 x 8 screws into blind posts with side-loaded nuts",
            "side_panel_mounts": "Separate glue-on covers, visible faces recessed 3 mm",
        },
        "limitations": [
            "No LCD, drives, keyboard, switch bodies or pretend electronics are in this assembly.",
            "The separate layout 3MF includes REFERENCE objects that must not be printed.",
            "Keyboard reference height and key shapes are illustrative, not measured.",
            "Existing keyboard pegs and the raised logo are removed within the new seating pocket.",
            "The first lower-center joint is behind the keyboard pocket at Y=80 mm.",
            "Cartridge compatibility, keyboard retention, USB clearance and RFID placement are unverified.",
            "Legacy interior details are retained inside a shared parametric outer shell; rounded towers extend above the split.",
            "The original speaker, keystone and IEC features are reused without scaling; actual hardware fit is unverified.",
            "The generic PSU pad has no verified supply dimensions or mounting pattern.",
            "Keyboard fascia is a located drop-in prototype; final retention is unverified.",
            "LCD module, drive and switch openings are still provisional hardware envelopes.",
            "Slicing, support strategy, screw length and printed fit are unverified.",
            "The 3MF is an assembled viewing model, not an arranged or sliced Bambu project.",
            "The original source STLs and original colored assembly are unchanged.",
        ],
    }
    (OUTPUT / f"{STEM}.json").write_text(json.dumps(manifest, indent=2) + "\n")
    with (PARTS / "parts.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    for name in ("backplate-power", "backplate-raspberrypi", "backplate-raspberrypi-caddy"):
        obsolete = PARTS / f"{name}.stl"
        if obsolete.exists():
            obsolete.unlink()
            print("Removed superseded generated part", name, flush=True)
    print(f"Exported {len(rows)} separate enclosure parts and {len(FASTENERS)} screw joints",
          flush=True)


if __name__ == "__main__":
    main()
