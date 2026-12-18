# Workshop kit measurements

[Open the mechanical dimension drawing (SVG)](workshop-dimensions.svg). All dimensions are in millimeters and refer to the current CAD design. The drawing omits wiring and simplifies geometry; use the [base STEP model](../models/workshop_box.step) for fabrication details.

| Part or feature | Dimension |
| --- | --- |
| Base only, width × depth × height | 254.00 × 299.10 × 119.53 |
| Base and tray walls | 3 thick; breadboard rails stand 7 above the tray floor |
| Main breadboard and pocket | Board: 165 × 125 × 7; clear pocket: 166 × 126 |
| Power breadboard and lane | Board: 165 × 55 × 7; clear lane: 56 wide; modeled rear adapter allowance: 25.4 |
| Ramp | 254 wide × 161.5 nominal along the slope; 45°; panel 4 thick |
| DC power supply | 117 across × 50 along the ramp; two 9 × 39 mounting wings, 135 overall. Body upper edge is 5 downslope from the crest. Each wing starts 4 above the lower body edge. |
| DC power supply with cables | Reserve 165 across the ramp: 135 across the wings plus 15 at each end. The envelope spans X = 7 to 172 and leaves 7.5 to the modeled multimeter. Actual plug fit is unverified. |
| LCD mount | 90 × 42 nominal face at 45°; four Ø3.2 holes on a 74 × 30 grid; right edge meets the outer rail face without overlap |
| OpenWorkshops wordmark | Approximately 82 × 22; raised 0.6 above the tray floor |
| Ramp openings | Ø15 PSU opening; 57.15-wide power-board opening reaches the tray floor |
| Multimeter stand slot | 45 wide × 5 along the ramp; center (212, 126.5) on the ramp face, 95 upslope from the lower ledges' bearing edge |
| Left rear wall opening | 50 front-to-back × 15 high; lower edge 5 above the compartment floor; rear edge 10 forward of the slot's front wall |
| [Slide-in rear cover](../models/workshop_rear_cover.step) | 247.4 wide × 116.53 high; 2.6 plate, 7.6 including tracks; seats in a 3.2-wide channel with 3-high lips |
| [Probe holder](../models/workshop_probe_holder.step) | 85 wide × 65 deep × 112 high; 70 deep with rails; 79 × 59 × 109 inside |
| Rear divider | Two original openings with a 7-wide center rib, plus a 16.4-wide rear opening separated from the original pair by an 8-wide rib |

The two dovetail rails are 60 mm long on 40 mm centers. The bin is offset 8.8 mm left of the track pair's center to clear the right rear-cover guide.

The installed probe holder sits 1.23 mm below the rear crest. The ramp ends at the top edge of the 130 × 65 × 32 mm meter envelope along the slope. The meter face projects above the crest because of its thickness. The slot center is 35 mm from the meter's top edge along the ramp.

## Ramp mounting coordinates

Measure X rightward from the ramp's left edge and Y **along the ramp**, uphill from the nominal lower edge, not the extended toe. Coordinates are hole centers.

The UNO and ESP32 PCB mounting-plane centers are both 45.32 mm above the base underside, halfway in height between the breadboard top and the PSU's lower edge.

| Feature | (X, Y) centers | Bore |
| --- | --- | --- |
| UNO R4, ports facing left | (28.35, 26.42), (29.62, 74.68), (80.42, 31.50), (80.42, 59.44) | Ø3.2 |
| ESP32, USB facing uphill | (101, 20.55), (101, 80.55), (158, 20.55), (158, 80.55) | Ø3.2 |
| PSU | (24.6, 117.5), (24.6, 142.5), (154.4, 117.5), (154.4, 142.5) | Ø3.2 nominal |
| PSU circular cutout | (13.5, 131.5), 1 mm clear of the left wing | Ø15 |

The PSU and ESP32 mounting patterns are provisional. Physical fit, plug clearance, and printed tolerances remain unverified. For placement and assembly details, see the [workshop README](../README.md) and [parametric model](../.github/cad/workshop_box.py).
