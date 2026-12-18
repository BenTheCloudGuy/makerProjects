"""Purpose: review and render existing retro STLs. Tier: L0. Env: none."""

import csv
import json
from pathlib import Path

import lib3mf
import numpy as np
import trimesh
from PIL import Image, ImageColor, ImageDraw, ImageFont
from scipy.spatial import cKDTree


ROOT = Path(__file__).resolve().parents[2] / "RETRO-COMPUTER"
SOURCE = ROOT / "STL"
OUTPUT = ROOT / "renders"
SUFFIX = "_PCBWay Community.stl"
CREAM = "#c9bea6"
DARK = "#383d42"


def load(name):
    return trimesh.load_mesh(SOURCE / (name + SUFFIX))


def world(mesh):
    result = mesh.copy()
    result.vertices = np.column_stack(
        (mesh.vertices[:, 0], -mesh.vertices[:, 2], mesh.vertices[:, 1])
    )
    return result


def draw(parts, width, height, elevation=23, azimuth=-58):
    el, az = np.radians([elevation, azimuth])
    camera = np.array([np.cos(el) * np.cos(az),
                       np.cos(el) * np.sin(az), np.sin(el)])
    right = np.array([-np.sin(az), np.cos(az), 0])
    up = np.cross(camera, right)
    basis = np.stack((right, -up, camera), axis=1)
    vertices = np.concatenate([mesh.vertices @ basis for mesh, _ in parts])
    low, high = vertices.min(axis=0), vertices.max(axis=0)
    scale = min(width / (high[0] - low[0]), height / (high[1] - low[1])) * 0.9
    center = (low + high) / 2
    pixels = np.full((height, width, 3), (237, 240, 242), dtype=np.uint8)
    depth = np.full((height, width), -np.inf)
    light = np.array([-0.4, -0.6, 1.0])
    light /= np.linalg.norm(light)
    for mesh, color in parts:
        projected = (mesh.vertices @ basis - center) * scale
        projected[:, :2] += [width / 2, height / 2]
        visible = mesh.face_normals @ camera > 0
        triangles = projected[mesh.faces[visible]]
        shades = 0.55 + 0.45 * np.maximum(mesh.face_normals[visible] @ light, 0)
        base_color = np.array(ImageColor.getrgb(color))
        for triangle, shade in zip(triangles, shades):
            x0, y0 = np.maximum(np.floor(triangle[:, :2].min(axis=0)), 0).astype(int)
            x1, y1 = np.minimum(
                np.ceil(triangle[:, :2].max(axis=0)), [width - 1, height - 1]
            ).astype(int)
            if x1 < x0 or y1 < y0:
                continue
            a, b, c = triangle
            denominator = ((b[1] - c[1]) * (a[0] - c[0])
                           + (c[0] - b[0]) * (a[1] - c[1]))
            if abs(denominator) < 1e-10:
                continue
            yy, xx = np.mgrid[y0:y1 + 1, x0:x1 + 1]
            xx, yy = xx + 0.5, yy + 0.5
            wa = ((b[1] - c[1]) * (xx - c[0])
                  + (c[0] - b[0]) * (yy - c[1])) / denominator
            wb = ((c[1] - a[1]) * (xx - c[0])
                  + (a[0] - c[0]) * (yy - c[1])) / denominator
            wc = 1 - wa - wb
            zz = wa * a[2] + wb * b[2] + wc * c[2]
            region = depth[y0:y1 + 1, x0:x1 + 1]
            mask = (wa >= -1e-7) & (wb >= -1e-7) & (wc >= -1e-7) & (zz > region)
            region[mask] = zz[mask]
            pixels[y0:y1 + 1, x0:x1 + 1][mask] = (base_color * shade).astype(np.uint8)
    return Image.fromarray(pixels)


def label(image, position, text, size=22):
    font = ImageFont.truetype("DejaVuSans.ttf", size)
    ImageDraw.Draw(image).multiline_text(
        position, text, font=font, fill="#29343b", anchor="ma", align="center"
    )


def render(parts, filename, title, elevation=23, azimuth=-58):
    image = Image.new("RGB", (1920, 1600), "#edf0f2")
    image.paste(draw(parts, 1800, 1320, elevation, azimuth), (60, 130))
    label(image, (960, 50), title, 34)
    label(
        image, (960, 1520),
        "Existing STL geometry | mm | no monitor, keyboard, plywood or electronics",
        22,
    )
    image.save(OUTPUT / filename)
    print("Rendered", filename, flush=True)


def export_3mf(assembly, path):
    wrapper = lib3mf.get_wrapper()
    model = wrapper.CreateModel()
    model.SetUnit(lib3mf.ModelUnit.MilliMeter)
    materials = model.AddBaseMaterialGroup()
    palette = {}
    for _, color in assembly.values():
        if color not in palette:
            rgba = wrapper.RGBAToColor(*ImageColor.getrgb(color), 255)
            palette[color] = materials.AddMaterial(color, rgba)
    objects = []
    for name, (mesh, color) in assembly.items():
        vertices = []
        for coordinates in mesh.vertices:
            vertex = lib3mf.Position()
            vertex.Coordinates[:] = coordinates
            vertices.append(vertex)
        triangles = []
        for indices in mesh.faces:
            triangle = lib3mf.Triangle()
            triangle.Indices[:] = indices
            triangles.append(triangle)
        obj = model.AddMeshObject()
        obj.SetName(name)
        obj.SetGeometry(vertices, triangles)
        obj.SetObjectLevelProperty(materials.GetResourceID(), palette[color])
        objects.append(obj)
    group = model.AddComponentsObject()
    group.SetName("Retro computer enclosure")
    identity = wrapper.GetIdentityTransform()
    for obj in objects:
        group.AddComponent(obj, identity)
    model.AddBuildItem(group, identity)
    model.QueryWriter("3mf").WriteToFile(str(path))
    print("Exported", path, flush=True)


def main():
    OUTPUT.mkdir(exist_ok=True)
    inventory = []
    meshes = {}
    for path in sorted(SOURCE.rglob("*.stl")):
        if path.parent.name == "MODEL4P":
            continue
        mesh = trimesh.load_mesh(path)
        relative = str(path.relative_to(SOURCE))
        meshes[relative] = mesh
        inventory.append({
            "file": relative,
            "triangles": len(mesh.faces),
            "x_mm": round(float(mesh.extents[0]), 3),
            "y_mm": round(float(mesh.extents[1]), 3),
            "z_mm": round(float(mesh.extents[2]), 3),
            "watertight": bool(mesh.is_watertight),
            "consistent_winding": bool(mesh.is_winding_consistent),
            "connected_bodies": int(mesh.body_count),
        })
    with (OUTPUT / "stl-review.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=inventory[0].keys())
        writer.writeheader()
        writer.writerows(inventory)

    lower = meshes["LARGE_PRINTER/lower-body-complete.stl"].copy()
    v = lower.vertices
    lower.vertices = np.column_stack((v[:, 0] - 177.5, v[:, 2], 56.725 - v[:, 1]))
    reference = np.concatenate([
        load(name).vertices
        for name in ("lower-body-br", "lower-body-tl", "lower-body-tr")
    ])
    transform, _, _ = trimesh.registration.icp(
        reference, lower.vertices, scale=False, max_iterations=30, threshold=1e-10
    )
    lower.apply_transform(np.linalg.inv(transform))
    distances = cKDTree(lower.vertices).query(reference)[0]
    print("Lower placement reference distances mm:",
          np.percentile(distances, [50, 95, 100]).round(5).tolist(), flush=True)

    assembly = {"lower_body": (world(lower), CREAM)}
    for name in (
        "upper-body-bl", "upper-body-br", "upper-body-tl", "upper-body-tr",
        "upper-body-bl-hook", "upper-body-br-hook",
        "display-cutout-l", "display-cutout-r",
        "display-retainer", "disk-drive-bay-cover",
        "backplate-raspberrypi", "backplate-raspberrypi-caddy", "backplate-power",
    ):
        color = DARK if name.startswith(("display-", "disk-")) else CREAM
        assembly[name] = (world(load(name)), color)
    parts = list(assembly.values())
    render(parts, "retro-assembled.png", "Retro computer | assembled STL enclosure")
    render(parts, "retro-rear.png", "Retro computer | rear STL enclosure", 25, 125)
    scene = trimesh.Scene()
    for name, (mesh, color) in assembly.items():
        mesh.visual.face_colors = [
            *ImageColor.getrgb(color), 255
        ]
        scene.add_geometry(mesh, node_name=name, geom_name=name)
    scene.units = "mm"
    scene.export(OUTPUT / "retro-assembled.glb")
    export_3mf(assembly, OUTPUT / "retro-assembled.3mf")
    manifest = {
        "source_units": "STL is unitless; millimeters follow the included 3MF files",
        "world_axes": "X right, Y rear, Z up",
        "lower_body_alignment": {
            "reference": ["lower-body-br", "lower-body-tl", "lower-body-tr"],
            "nearest_vertex_mm_p50_p95_max":
                np.percentile(distances, [50, 95, 100]).tolist(),
            "refinement_transform": np.linalg.inv(transform).tolist(),
        },
        "assembly_objects": list(assembly),
        "notes": [
            "No source STL or 3MF was modified.",
            "Alternative backplates and disk caddy are not stacked in the assembly.",
            "The loose clamp and custom jack inserts have no verified assembly placement.",
            "No electronics, monitor, keyboard, fasteners, hinges or plywood modeled.",
            "This is a geometry preview, not a physical fit certification.",
        ],
        "inventory": inventory,
    }
    (OUTPUT / "assembly-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    items = list(meshes.items())
    for page, offset in enumerate(range(0, len(items), 10), start=1):
        image = Image.new("RGB", (2400, 1300), "#edf0f2")
        for index, (name, mesh) in enumerate(items[offset:offset + 10], start=1):
            col, row = (index - 1) % 5, (index - 1) // 5
            tile = draw([(mesh, CREAM)], 470, 450)
            image.paste(tile, (col * 480 + 5, row * 600 + 200))
            name_label = name.replace(SUFFIX, "").replace(".stl", "")
            name_label = name_label.replace("LARGE_PRINTER/", "LARGE_PRINTER/\n")
            name_label = name_label.replace("lattepanda-alpha-delta", "lattepanda-\nalpha-delta")
            label(image, (col * 480 + 240, row * 600 + 110),
                  name_label + ("\nOPEN MESH" if not mesh.is_watertight else ""), 17)
        label(image, (1200, 25),
              f"Retro computer | STL inventory {page} | native export orientations", 28)
        filename = f"stl-inventory-{page}.png"
        image.save(OUTPUT / filename)
        print("Rendered", filename, flush=True)
    print(f"Reviewed {len(inventory)} STL files; outputs: {OUTPUT}", flush=True)


if __name__ == "__main__":
    main()
