# Edison Phonograph Prop

Convert a Thomas Home Phonograph TP-177 replica into a functional Call of
Cthulhu tabletop prop. Players will load physical cylinder records that identify
and play matching audio while the visible mechanism turns and travels along
the record, creating the appearance of a working cylinder phonograph.

Audio will come from MP3 files, not from grooves in the printed records.

## Planned hardware

| Component | Purpose |
| --- | --- |
| TP-177 replica | Base cabinet, horn, and visible phonograph assembly. |
| Raspberry Pi 4B | Read record identifiers, select MP3s, play audio, and control the motor. |
| RFID reader | Identify the tag fitted inside each cylinder record. |
| SD card | Store MP3 recordings and the RFID-to-audio mapping. |
| Speaker and audio electronics | Play the selected recording. |
| Motor and suitable driver/power supply | Drive the visible mechanical motion under Pi control. |
| Rubber belt or band | Transfer motor rotation to the upper record mechanism. |
| Screw-driven carriage | Move the playback head slowly along the cylinder and provide return travel. |
| 3D-printed cylinder records | Interchangeable physical recordings, each containing an RFID tag. |

These are planned components, not a completed or verified build. The motor is
to be controlled by the Pi through suitable drive electronics, not powered
directly from a GPIO pin.

## Intended experience

1. A player places a tagged cylinder record onto the phonograph.
2. The RFID reader identifies the cylinder.
3. The Pi maps that tag to an MP3 stored on the SD card.
4. During playback, the motor turns the cylinder through a rubber belt or band.
5. The playback-head carriage moves slowly along the length of the rotating
   cylinder, simulating mechanical playback.
6. The mechanism can return the carriage for another playback.

Playback triggering, stopping, and the return sequence remain design decisions.
The RFID tag selects the recording; the printed cylinder is a physical prop,
not the audio storage medium.

## Mechanical concept

The proposed drive turns the upper record assembly using a belt or rubber band.
A rotating screw will translate rotation into slow linear movement of the
playback-head carriage along the record.

The goal is back-and-forth carriage travel. The screw arrangement, drive ratio,
and method of reversing or returning the carriage have not yet been selected.
Record rotation and carriage travel need to be coordinated visually, but audio
playback does not depend on reading the cylinder surface.

## Decisions still to make

- Motor, driver, power supply, and belt routing.
- Final cylinder dimensions, mounting, and RFID tag placement.
- RFID reader model and reliable reading position.
- Screw pitch, carriage guides, travel limits, and return mechanism.
- Speaker placement, amplification, and Pi audio output.
- Playback controls and behavior when a record is removed or changed.
- Software and the format of the tag-to-MP3 mapping.

## First-pass CAD concept

Created 2026-12-18 with the established build123d/OpenCascade, trimesh,
NumPy/SciPy, lib3mf, and Pillow toolchain, using direct Python rather than an MCP
interface. The user authorized provisional dimensions based on photographs and
online references. These are simplified visual concepts, not dimensionally
accurate copies or functional replacement parts.

### Files

- [12 separate component STLs](models/concept-v1/STL/).
- [Colored upper-mechanism assembly](models/concept-v1/tp177-upper-concept.3mf).
  It contains the same component geometry as the individual STLs, in assembled
  positions. It is not a sliced or multi-plate print project.
- [Cylinder record STL](models/concept-v1/STL/05-cylinder-record.stl).
- Views of the exported geometry: [front](models/concept-v1/assembled-front.png),
  [rear](models/concept-v1/assembled-rear.png),
  [top](models/concept-v1/assembled-top.png),
  [side](models/concept-v1/assembled-side.png),
  [underside](models/concept-v1/assembled-underside.png), and
  [exploded](models/concept-v1/exploded.png).
- [Parametric generator](.github/cad/tp177_concept.py).
- [Dimensions and placement transforms](models/concept-v1/manifest.json).
- [Exported-geometry validation report](models/concept-v1/geometry-report.json).

![Provisional TP-177 upper mechanism](models/concept-v1/assembled-front.png)

### Components and provisional dimensions

All dimensions are millimeters. The STL column gives rounded bounding-box
dimensions in the exported print orientation; no printer volume is assumed.
Overall assembled bounds are 300 x 150 x 121 mm, excluding the horn and cabinet.

| STL prefix | Component | Quantity | Approximate STL bounds |
| --- | --- | --- | --- |
| `01` | Stepped bedplate with cosmetic recess and provisional corner holes | 1 | 300 x 150 x 17 |
| `02` | Left and right spindle supports | 2 | 24 x 42 x 59 each |
| `03` | Left and right rear-guide supports | 2 | 22 x 24 x 62 each |
| `04` | Mandrel and integral concept axle | 1 | 58 x 58 x 280 |
| `05` | Hollow cylinder record with decorative rings | 1 | 56 x 56 x 100 |
| `06` | Smooth rear guide rail | 1 | 8 x 8 x 288 |
| `07` | Carriage bridge and horn socket | 1 | 32 x 90 x 63 |
| `08` | Reproducer-style cylindrical housing | 1 | 42 x 42 x 32 |
| `09` | Separate reproducer face ring | 1 | 42 x 42 x 5 |
| `10` | Concept belt pulley | 1 | 46 x 46 x 10 |

The record is nominally 100 mm long, 56 mm outside diameter, and 46 mm bore.
The mandrel body is nominally 45.4 mm diameter. These are provisional mating
dimensions, not a historically specified cylinder taper or a proven printed fit.

### Reference basis

- The local TP-177 gallery, particularly photos `02` and `03`, informed the
  stepped plate, supported shafts, carriage, and reproducer/horn socket shapes.
- A [TP-177 seller listing](https://www.ebay.com/itm/920116632004) reports a
  cabinet 14.5 inches wide, 8.5 inches deep, and 7 inches high. This is a rough
  scale reference, not a measurement of our unit. The 300 x 150 mm bedplate is
  a provisional design choice within that reported cabinet footprint.
- A [Smithsonian cylinder record entry](https://americanhistory.si.edu/collections/nmah_1858654)
  has indexed measurements of 3 7/8 x 2 3/16 inches
  (98.425 x 55.5625 mm). The provisional 100 x 56 mm record approximates that
  historical example, not a measured TP-177 part. The page itself returned HTTP
  403 during retrieval; its dimensions were available in the search result.
- An [existing Fireside carrier-arm model](https://cults3d.com/en/3d-model/various/edison-phonograph-arm-rebuilt-carrierarm-carrier-fireside-rare)
  appeared in searches, but was not downloaded or reused. It is not verified as
  TP-177-compatible. No verified TP-177 source STL was located in this search.

### Validation and limitations

One approved validation pass reopened all 12 STLs and the colored 3MF:

- All STLs had one connected body, closed/watertight meshes, consistent winding,
  positive volume, and minimum print Z at zero.
- STL dimensions matched the generated manifest within 0.001 mm.
- Native lib3mf read-back reported no warnings. All 12 named mesh objects
  matched their STL geometry within 0.001 mm and retained their intended colors.
- Static pairwise mesh intersections found no interference above 0.01 cubic
  millimeters at the illustrated carriage position.
- Front, rear, top, side, underside, and exploded previews were visually
  inspected. The shapes remain simplified rather than faithful cast replicas.

This does not validate carriage travel, assembly sequence, load capacity,
friction, physical fit, or print quality. There is no lead screw, feed nut,
motor mount, belt, fastener system, or RFID pocket yet. The pulley has no
locking hub, and housing/carriage contact surfaces have no designed joint.
The smooth guide rail and integral mandrel axle are concept printable geometry,
not selected production hardware. The large horn and cabinet are excluded.

The cylinder rings are decorative, not a playable helical groove. RFID tag
dimensions and installation remain undecided. Printer and usable volume are
unknown; the bedplate spans 300 mm, while the current rail and mandrel export
orientations stand 288 mm and 280 mm tall. Do not treat these as print-ready or
support-free parts.

### Regeneration

The following command regenerates and overwrites this concept's STLs, assembly,
manifest, and five initial previews. It does not rerun validation or refresh the
validation report; obtain approval before checking revised exports. Run from the
superproject root using the existing CAD environment:

```bash
.github/temp/workshop-cad-venv/bin/python - <<'PY'
import runpy
runpy.run_path(
    "services/makerProjects/EDISONPHONOGRAPH-PROP/.github/cad/tp177_concept.py",
    run_name="__main__",
)
PY
```

The shared Pillow renderer is imported from the makerProjects CAD helpers.
No new packages were installed for this concept.

## Design references

- [Original Edison phonograph reference photos](images/) provide historical
  styling and mechanical inspiration.
- [TP-177 reproduction photos](images/tp-177-reproduction/) document the replica
  being used as the design basis.
- [TP-177 source notes](images/tp-177-reproduction/README.md) identify the photo
  source and the outcome of the initial schematic/manual search.
