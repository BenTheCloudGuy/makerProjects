# RETRO COMPUTER #

This is a retro computer that will be used as an interactive prop for my TTRPG games. It is modeled after DEC. 

![alt text](IMG/retro_pc_01.jpg)

## Parts List ## 

- ([AMAZON](https://www.amazon.com/dp/B0C7Z3ZY3P?ref_=ppx_hzsearch_conn_dt_b_fed_asin_title_9&th=1)) UPERFECT 2K 144Hz Portable Gaming Monitor 18" 2560x1600 QHD 
- ([AMAZON](https://www.amazon.com/dp/B078SSL5TH?ref_=ppx_hzsearch_conn_dt_b_fed_asin_title_3&th=1)) Solid Brass Napanee Offset Cabinet Hinges
- ([HOMEDEPOT](https://www.homedepot.com/p/Columbia-Forest-Products-1-4-in-x-4-ft-x-8-ft-PureBond-Birch-Plywood-actual-0-188-in-x-48-in-x-96-in-165891/100092485)) 1/4 in. x 4 ft. x 8 ft. PureBond Birch Plywood

## STL's ## 

This folder contains the STLs that can be used to 3d Print the parts for the computer. 

([LINK](https://www.pcbway.com/project/shareproject/DEC_Mini_a_full_sized_fully_working_3D_printable_beautiful_retro_computer_af3e515a.html))

## Existing STL assembly review ##

Reviewed all 28 STL files on 2026-12-13 without modifying the source meshes.

- [Assembled enclosure render](renders/retro-assembled.png) and [rear render](renders/retro-rear.png).
- [Colored 3D assembly (3MF)](renders/retro-assembled.3mf), with named parts,
  cream and charcoal base materials, and millimeter units. The parts are grouped
  into one assembled build item, not arranged as separate prints.
- [Colored 3D assembly (GLB)](renders/retro-assembled.glb).
- Individual part sheets: [1](renders/stl-inventory-1.png), [2](renders/stl-inventory-2.png), [3](renders/stl-inventory-3.png).
- [Per-file dimensions and mesh review (CSV)](renders/stl-review.csv).
- [Assembly sources, placement evidence and exclusions](renders/assembly-manifest.json).

27 meshes are watertight. `LARGE_PRINTER/screen-frame-complete.stl` is not
watertight; the preview instead uses the two watertight `display-cutout` halves.
The file named `lower-body-bl_PCBWay Community.stl` contains a full-width,
two-body lower assembly rather than a single bottom-left quarter. Do not combine
it with the other lower quarters as though it were one quarter.

The assembly uses the Raspberry Pi backplate and caddy, power backplate and disk
bay cover. Alternative plates and the disk caddy are shown separately in the
part sheets. Loose clamps and custom jack inserts have no verified placement
and are excluded. Monitor, keyboard, electronics, plywood, hinges and fasteners
are not modeled. This is an enclosure geometry preview, not a physical fit check.

The [render helper](../.github/cad/render_retro.py) uses the existing workshop CAD
Python environment with trimesh, NumPy, Pillow and lib3mf. The 3MF retains the
mesh resolution and per-part colors; standard STL cannot store these colors.
The helper uses CPU depth-buffered
rendering because VTK's graphics backend is unavailable on this host. It does not
reconstruct editable build123d solids from the imported triangle meshes.

![Assembled STL enclosure](renders/retro-assembled.png)

## Model 4P-inspired enclosure parts ##

Revision 3 is an assembly of ten separate enclosure parts, not a
single-piece shell or a model of the electronics. The original source STLs and
original assembly are unchanged.

- [Revision 3 full-color assembled 3MF](renders/retro-model4p-r3-assembled.3mf) and [GLB](renders/retro-model4p-r3-assembled.glb).
- [Individual print-oriented STLs](STL/MODEL4P/) and [per-part dimensions](STL/MODEL4P/parts.csv).
- [Assembled preview](renders/retro-model4p-r3-assembled.png) and [exploded preview](renders/retro-model4p-r3-assembled-exploded.png).
- [Keyboard and cartridge layout 3MF](renders/retro-model4p-r3-layout.3mf),
  [layout preview](renders/retro-model4p-r3-layout.png) and [top layout view](renders/retro-model4p-r3-layout-top.png).
  This separate viewing model includes illustrative `REFERENCE` hardware objects;
  use the individual enclosure STLs for printing.
- Views: [front](renders/retro-model4p-r3-assembled-front.png),
  [right](renders/retro-model4p-r3-assembled-right.png),
  [rear](renders/retro-model4p-r3-assembled-rear.png),
  [top](renders/retro-model4p-r3-assembled-top.png),
  [underside](renders/retro-model4p-r3-assembled-underside.png).
- [Parts and joint generator](../.github/cad/retro_model4p_parts.py),
  [shared parametric geometry](../.github/cad/retro_model4p_concept.py)
  and [joint locations and assumptions](renders/retro-model4p-r3-assembled.json).

The nominal 380 mm-wide case retains the integrated keyboard tray and rounded
DEC styling. The centered LCD aperture is 182.88 x 137.16 mm, corresponding to a
9-inch 4:3 active area. The right panel has two vertical drive openings; the left
panel has openings for two rotary controls, power and reset. Actual LCD, drive,
keyboard and switch bodies are deliberately excluded from this assembly.
The screen bezel has a curved inward return, 12 mm overall depth, and retains
the 9-inch active opening at the rear. The two black side covers are printed
separately, glued into backed recesses, and have visible faces 3 mm behind the
cream front surface.

### Rear bay, speakers and PSU pad ###

The rear has one continuous port bay with a single flush 312 x 60 mm glue-in
plate. The center divider, raised plate borders and six plate screw tabs are
removed. The plate has two keystone sockets, the IEC power inlet and its two
functional mounting holes; the remaining area is blank, without Raspberry Pi
port cutouts. Its nominal face thickness is 3 mm, with 0.1 mm adhesive space
behind it. The keystone retaining frames extend inward, not beyond the case.

The keystone frames are copied without scaling from
[3-Key-Jack.stl](STL/3-Key-Jack.stl). Their front openings are approximately
15 x 16.5 mm. The IEC aperture and mounting-hole spacing come from
[the original power plate](STL/backplate-power_PCBWay%20Community.stl), not a
new guessed pattern. Actual jack and IEC hardware fit remains unverified.

Each side has the original DEC four-speaker-mount pattern and eleven grille
slots, rigidly aligned onto a flat carrier. The original source is
[upper-body-tr](STL/upper-body-tr_PCBWay%20Community.stl); the
[DEC build guide](https://decmini.tin.cat/build/guide/) identifies its intended
65 mm speakers. Exported mounting bores measure approximately 4.8 mm across
on a 52.33 mm square pattern. The mounts are integral with the upper halves.

The left base has a generic 150 x 130 mm flat PSU pad, with its top at Z=12 mm.
The old caddy and mounting clutter in that area are removed. There is no
PSU-specific drilling pattern or modeled power supply; dimensions and final
mounting will be tuned against the actual hardware.

### Left keyboard and sideways cartridge ###

The keyboard insert measures 12.5 x 4 inches, or 317.5 x 101.6 mm, as supplied
by the owner. Its locating pocket is 318.5 x 102.6 mm, with 0.5 mm clearance per
side. The insert center is X=-11.25, Y=6 mm; its left edge is 20 mm inside the
nominal case boundary. The pocket has a flat seat at Z=4.2 mm and a shallow
surrounding locating rim. Actual PCB underside clearance, depth, cable routing
and retention remain unverified.

The redundant legacy channels around the keyboard are removed. Two separately
printed 2 mm-thick fascia halves fill the surrounding deck, with a matching
keyboard opening and clearance around the cartridge well. They sit on a
perimeter ledge as removable drop-in trim; they are not replacement keycaps.
Final retention and detailed keyboard fit remain unverified.

The right-hand cartridge stands upright with its label facing sideways. Its
slot runs front-to-back rather than across the keyboard. Starting from a
[community-reported 97 x 81 x 20 mm cartridge size](https://nfggames.com/forum2/index.php?topic=1266.0),
the provisional design envelope is 82 mm wide x 98 mm tall x 20 mm thick.
This is a planning allowance, not a universal Atari cartridge standard.

The slot opening is 22 mm across X x 84 mm along Y, centered at X=165, Y=-6 mm.
It gives the reference cartridge 1 mm clearance per side. The integral guide
well is 28 x 90 mm externally, with its top at Z=28 mm and floor at Z=4.2 mm.
The well and keyboard surround are clipped 0.5 mm inside the base's floor
outline so neither projects beyond the rounded front contour. The keyboard
pocket is set back from the front lip, and the well's front corner follows that
contour rather than forming an overhanging corner.
The keyboard and cartridge reference envelopes were inspected in the exported
3MF with no solid overlap against the enclosure. No case widening was needed:
the nominal width remains 380 mm.

The print-only 3MF still contains ten enclosure parts. The separate layout 3MF
adds a measured-footprint keyboard reference with illustrative key heights and
a blank cartridge sizing envelope. Neither is exported as a printable STL.
The cartridge shell, RFID tag placement and reader mounts are future work;
there is no electrical cartridge connector in this model.

### Separate prints for the H2S ###

The [official H2S build volume](https://bambulab.com/en-us/h2s/tech-specs) is
340 x 320 x 340 mm. Each exported STL was reopened as one connected, watertight
mesh and measured within that volume in its saved orientation.

| Parts | Quantity | Saved print dimensions, X x Y x Z (mm) |
| --- | --- | --- |
| Lower body, left and right, including mounting towers | 2 | Approximately 334.10 x 190 x 97.43 each |
| Upper body, left and right | 2 | 195.59 x 239.86 x 190 each |
| Rounded LCD bezel, including blind rear posts | 1 | 210 x 154 x 12 |
| Control panel | 1 | 48 x 154 x 2 |
| Dual-drive panel | 1 | 64 x 154 x 2 |
| Combined rear plate, including keystone retainers | 1 | 312 x 60 x 10.11 |
| Keyboard fascia, left and right | 2 | 186.7 x 115.3 x 2 each |

Upper halves are oriented on their outer sidewalls; lower halves are rotated
90 degrees on the plate. The screen bezel is face-down with its rear posts up;
the flat control and drive covers are face-up. The lower halves
leave about 2.9 mm per side along the H2S X dimension before any brim or slicer
exclusions. The combined rear plate prints face-down with its retaining frames
up; the keyboard fascia halves print flat. Slicing and support settings remain
unverified, particularly around the wide rear bay and keystone latches.

### Removable joints ###

The case halves have integral M3 lugs, 3.4 mm clearance bores, screw-head recesses
and 5.8 mm across-flats hex-nut pockets. The case joints remain removable.
The screen bezel is fastened from inside the case into blind rear posts, with
no screw holes through its visible face. The control and drive covers have no
screw holes and are glued into their recessed seats.

Eight rounded D-profile towers are integral with the base: four at the sides
and four at the rear, extending the former rear-mount locations upward. Their
undersides rise 2 mm for each 1 mm of inward projection, rather than forming
unsupported rectangular shelves. Teardrop clearance bores and point-up hex-nut
pockets avoid flat hole roofs in the base-print orientation. These mount
features are designed to avoid supports; slicer behavior and actual printing
have not been verified.

| New joint | M3 socket-head screws | M3 hex nuts |
| --- | --- | --- |
| Upper center seam, five locations | 5 x 25 mm | 5 |
| Lower center seam, three locations | 3 x 25 mm | 3 |
| Upper to lower body, four side and four rear screws | 8 x 20 mm | 8 |
| Screen bezel, accessed from the rear | 4 x 8 mm | 4 |

These are nominal design lengths; actual screw and nut fit is unverified.
IEC inlet and speaker fasteners are not included in this case-joint table.

1. Install the seam nuts and bolt each body's left and right halves together
   while their interiors are accessible.
2. Fit the keystones and IEC inlet to the combined rear plate and glue the plate
   flush into its seat. Place the upper-to-lower nuts in the eight rounded base
   towers. The towers belong to the lower parts, not the upper shell.
3. Seat the upper body over the towers. Insert the eight upper-to-lower screws
   from the outside through the side and rear walls into those towers. The former
   vertical fasteners and underside access holes are removed.
4. Side-load four nuts into the screen bezel's rear posts before inserting the
   posts into their hidden case sockets. Fasten the bezel from inside the case.
   The front face remains unpierced; the LCD module's actual mounting remains
   hardware-specific and unverified.
5. Glue the control and drive covers into the 3 mm-deep visible recesses.
   They have no screw fixings.
6. Locate the separately printed keyboard fascia halves on their ledge around
   the keyboard and cartridge well.

The top and base now come from one continuous parametric outer profile, split
at Z=81.43 mm. There is no patched-on mating band or stepped outer ledge.
Compatible legacy interior details are retained inside that envelope, while
the raised rear-center web is removed and the interior floor is made planar.
The intentional straight joint between separately printed halves remains;
the protruding triangular legacy feature does not.
The upper and base meshes were inspected with no solid interference, and
sampled front seam positions agree within 0.001 mm in the exported 3MF.
The keyboard pocket removes the inherited keyboard pegs and raised logo within
its footprint. The first lower-center joint is moved behind the pocket to
Y=80 mm. The hollow upper body is newly generated, then split
at the center with matching screw joints. Each print-only 3MF component corresponds to
one exported STL.

This is a printable enclosure prototype, not a physically verified hardware
fit. LCD module dimensions, actual speaker and keystone fit, PSU dimensions,
keyboard retention, drive retention, switch bodies, mounts and clearances remain
unverified. The 3MF is for assembled viewing, not a sliced or multi-plate Bambu
Studio project. The generator uses the existing CAD environment plus
`manifold3d` 4.0.0, with native 64-bit booleans for the retained legacy interior details.


## CODE ##

This directory contains the code used to configure the Raspberry PI for retro computer. 