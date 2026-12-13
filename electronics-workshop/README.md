# Learn Electronics Workshop # 

An introduction to electronics through hands-on learning about tools, hardware, and code.

See the [workshop plan and project ideas](doc/plan.md) for learning goals, proposed activities, and planning decisions.

## Workshop Base and Box ##

An open-top breadboard tray with an integrated rear **45-degree mounting ramp**.

Viewed from the front:

- Breadboards: **165 mm left-to-right x 145 mm front-to-back**, with power on the left and ESP32 on the right.
- Rear ramp: **Raspberry Pi 3 Model B on the left**, ELEGOO UNO R4 WiFi on the right.
- Both ramp-mounted boards are rotated in their own plane so the Pi USB/Ethernet connectors face left and the UNO USB/barrel-jack connectors face right.

| Design feature | Dimension |
| --- | --- |
| Printed body, width x depth x height | 190.00 x 224.57 x 61.90 mm, excluding electronics |
| Adhesive breadboard pocket | 166 x 146 mm; 0.5 mm clearance on each side |
| Base / tray wall thickness | 3 mm |
| Tray wall height | 6 mm above the pocket floor |
| Ramp surface | 190 x 80 mm, tilted 45 degrees |
| Ramp thickness | 4 mm, with three integral support webs |
| Board standoff height | 6 mm normal to the ramp |
| Gap between ramp-mounted PCB envelopes | 12 mm |
| Pi mounting pattern | 58 x 49 mm; four 2.8 mm clearance bores for M2.5 hardware |
| UNO mounting pattern | Four 3.2 mm clearance bores at the published UNO coordinates |

### CAD Files ###

- [Printable STL](models/workshop_box.stl) - one body, millimeter scale.
- [Editable STEP](models/workshop_box.step) - printable body only; no electronics.
- [Body preview](models/workshop_box.png).
- [Layout preview](models/workshop_box_layout.png) - illustrative electronics, not parts to print.
- [Parametric build123d source](.github/cad/workshop_box.py) - dimensions and mounting coordinates used to generate the body.

![Workshop layout preview](models/workshop_box_layout.png)

The layout preview uses simplified board/component envelopes. Breadboard thickness (9 mm), power-module height (18 mm), and ESP32 height (10 mm) are visualization parameters, not newly verified hardware measurements. The UNO preview is rectangular rather than its full irregular PCB contour. The printed part uses the sourced Pi/UNO hole patterns; power and ESP32 remain on the breadboard, with no separate screw fixtures.

### Assembly and Printing ###

1. Print the body with its flat base on the build plate. Its footprint requires at least 190 x 224.57 mm of usable build area, plus any brim or slicer margin.
2. Seat the breadboard assembly in the pocket and attach it using its adhesive backing.
3. Mount the Pi with four M2.5 screws and nuts, and the UNO with four M3 screws and nuts. The bores pass through both the 6 mm standoffs and 4 mm panel; 16 mm screws are a starting hardware choice, allowing for PCB thickness and nuts.
4. Arrange the breadboard power supply on the left and ESP32 on the right, as shown.

The mounting panel has open access underneath for nuts and wiring. Printing tolerances, material, and slicer support decisions are not yet physically tested.

### Geometry Verification ###

The exported design passed the build123d MCP validity gate as **one watertight, manifold solid**, with no open or non-manifold mesh edges. Geometry checks verified:

- An unobstructed 166 x 146 mm breadboard pocket.
- Eight through-bores, with the expected coordinates, diameters, and 45-degree axes.
- A 12 mm separation between the Pi and UNO preview boards.
- No volumetric interference between the printed body and the illustrative hardware envelopes.

The Pi mounting dimensions come from the [official Raspberry Pi 3 Model B mechanical drawing](https://pip-assets.raspberrypi.com/categories/520-raspberry-pi-3-model-b/documents/RP-008335-DS-1-raspberry-pi-3-b-mechanical-drawing.pdf): an 85 x 56 mm PCB, mounting centers at `(3.5, 3.5)`, `(61.5, 3.5)`, `(3.5, 52.5)`, and `(61.5, 52.5)` mm from the drawing's lower-left PCB corner, and four 2.75 +/- 0.05 mm PCB holes. UNO sources are detailed below.

## Hardware ##

Hardware identified from the supplied photographs: an ELEGOO UNO R4 WiFi, a separate 30-pin ESP32 development board, an ELEGOO breadboard power supply, and a multi-section solderless breadboard. The ELEGOO UNO R4 WiFi Super Starter Kit case is also pictured; its contents have not been individually inventoried.

### Measurements ###

All dimensions are in millimeters. The tables below collect published mechanical data for CAD layout, with links to the drawings, footprints, and 3D models. **Measured** means supplied by the owner; **published** means taken from the linked source. Board-family differences and conflicting source dimensions are identified where they affect the geometry.

| Hardware | Dimensions | Source / CAD basis |
| --- | --- | --- |
| Breadboard assembly | 145 x 165 | Measured by owner; height not supplied. |
| ELEGOO UNO R4 WiFi | Published board outline: 68.58 x 53.34; four 3.2 diameter mounting holes | Section 13, page 20 of the [datasheet supplied by ELEGOO](https://wiki.elegoo.com/oshw-getting-started-kits/1.6_uno_r4_wifi_data_sheet-english.zip). ELEGOO distributes the Arduino ABX00087 manual; mounting coordinates and full reference CAD are below. |
| ESP32 development board | Published 30-pin, four-hole footprint body: 50.95 x 28.51; mounting grid 46.95 x 24.51; holes 3.0 diameter | [Community DevKit V1 mounting footprint](https://github.com/blueteamvillage/btv_dc32_badge/blob/4fcc86fca9896648e6a95be87f5168b89175896e/eda/camera_badge/lib_fp/0_local.pretty/ESP32_DEVKIT_V1_W_MOUNTING.kicad_mod). Candidate for the photographed layout, not a manufacturer identification; coordinates and associated STEP model are below. |
| ELEGOO breadboard power supply | Published MB-V2 size: 53.34 x 35.56 (2.1 x 1.4 inches) | [Datasheet distributed in an archived ELEGOO kit](https://archive.org/download/ElegooStarterKit/elegoo.iso/Datasheet%2FELEGOO%20Uno%20Kit%20Breadboard%20Power%20Supply%20Module.pdf). Generic MB102 drawings differ; dimensions are separated below rather than mixed. |
| Starter kit storage case | Not measured | No verified dimensions available from the supplied information. |

The photographs establish the relevant board layouts and connector types; numeric CAD geometry comes from the linked mechanical sources and the supplied breadboard measurement. Cable/plug envelopes and printing allowances are design parameters, separate from nominal component dimensions.

### ELEGOO UNO R4 WiFi ###

Identified by the ELEGOO UNO R4 WiFi markings in the board photograph.

#### Specifications ####

| Feature | Specification |
| --- | --- |
| Main processor | Renesas RA4M1, 32-bit Arm Cortex-M4, 48 MHz |
| Main processor memory | 256 KB Flash, 32 KB SRAM, 8 KB EEPROM |
| Wireless coprocessor | ESP32-S3; separate from the standalone ESP32 board below |
| Wireless hardware | 2.4 GHz Wi-Fi 4; Bluetooth 5 LE |
| Logic levels | 5 V main GPIO; 3.3 V Qwiic and ESP32-S3 |
| Digital I/O | 14 pins, D0-D13 |
| PWM outputs | D3, D5, D6, D9, D10, D11 |
| Analog inputs | 6 pins, A0-A5; up to 14-bit ADC resolution |
| Analog output | 12-bit DAC on A0 |
| GPIO current limit | 8 mA per I/O pin |
| Wired interfaces | UART, SPI, I2C; separate 3.3 V Qwiic I2C connector |
| USB | USB-C for programming, serial communication, and 5 V power |
| External power input | 6-24 V through barrel jack or VIN; ELEGOO recommends 7-12 V for thermal stability |
| Display | Built-in 12 x 8 red LED matrix, 96 LEDs |
| Other features | Real-time clock, USB keyboard/mouse HID capability, reset button |

#### Capabilities ####

- Read switches and analog sensors, generate PWM, and interface with external sensor and actuator modules.
- Display icons, scrolling text, and animations on the built-in LED matrix.
- Build Wi-Fi-connected projects, including web controls, network time, and IoT integrations.
- Connect Qwiic sensors through the secondary I2C bus (`Wire1`); the main I2C bus uses `Wire`.
- Emulate a USB keyboard or mouse and keep time using the RTC.
- Use compatible UNO shields; check each shield's electrical requirements and software/library compatibility.

Bluetooth hardware is present, but usable functions depend on the installed coprocessor firmware and libraries. Main GPIO is 5 V; Qwiic and ESP32-S3 pins are not 5 V-tolerant.

Sources: [ELEGOO UNO R4 documentation hub](https://wiki.elegoo.com/en/oshw-getting-started-&-kits/uno-r4), [ELEGOO board specifications and introduction](https://wiki.elegoo.com/en/oshw-getting-started-&-kits/FIRST-UNO-R4).

#### Mechanical Data and CAD Sources ####

ELEGOO's own download contains the Arduino UNO R4 WiFi ABX00087 manual, modified 18 March 2026. Its page 20 includes the board outline, mounting pattern, and side views. Arduino's manufacturing archive independently supplies the same hole pattern as non-plated 0.12598-inch drills (approximately 3.2 mm).

Coordinate system: top view, connectors at the left; origin at the lower-left corner of the rectangular board envelope, next to the power/analog header edge. X increases along the 68.58 mm length away from the USB/barrel-jack edge; Y increases toward the digital-header edge.

| Mounting hole | X | Y | Diameter |
| --- | --- | --- | --- |
| Power/analog side, connector end | 13.97 | 2.54 | 3.20 |
| Digital side, connector end | 15.24 | 50.80 | 3.20 |
| Power/analog side, far end | 66.04 | 7.62 | 3.20 |
| Digital side, far end | 66.04 | 35.56 | 3.20 |

| Mechanical feature | Published geometry |
| --- | --- |
| Board envelope | 68.58 x 53.34 |
| Board contour | Non-rectangular UNO outline; exact perimeter, corner arcs, and chamfers are in `PCB.GM4` in the manufacturing archive |
| Main female-header height | 8.5 above the top PCB surface, per the manual's side view |
| USB-C height | 3.0 above the top PCB surface, per the manual's side view |
| Main female-header body width | 2.5, per the manual's end view |
| PCB thickness | Source conflict: the ELEGOO-supplied manual's side view labels 1.0; the [Arduino shield guide](https://docs.arduino.cc/tutorials/uno-r4-minima/shield-guide/) specifies 1.6. Keep this as a separate CAD parameter rather than silently combining the sources. |
| Reference USB-C component | Hirose CX90B-16P, from Arduino's BOM |
| Reference barrel jack | 4UCON 19TW-746, 2.1 x 5.5 mm connection, from Arduino's BOM |
| Reference Qwiic component | JST SM04B-SRSS-TB(LF)(SN), from Arduino's BOM |

Source files for subsequent CAD work:

- [ELEGOO-provided datasheet ZIP](https://wiki.elegoo.com/oshw-getting-started-kits/1.6_uno_r4_wifi_data_sheet-english.zip): section 13, page 20 is the mechanical drawing.
- [Official Arduino CAD/manufacturing ZIP](https://raw.githubusercontent.com/arduino/docs-content/main/content/hardware/uno/boards/uno-r4-wifi/downloads/ABX00087-cad-files.zip): Altium PCB, Gerbers, NC drills, BOM, and `Additional files/PCB(ABX00087).step`.
- [Official Arduino assembled STEP ZIP](https://raw.githubusercontent.com/arduino/docs-content/main/content/hardware/uno/boards/uno-r4-wifi/downloads/ABX00087-step.zip): a 3D reference for connector bodies, headers, and component clearances, rather than a PCB-only rectangle.

The Arduino BOM and 3D models describe the reference assembly. ELEGOO supplies its mechanical manual, but the photographed ELEGOO board is not established to use every identical connector part.

### ESP32 Development Board (30-Pin, DevKit V1-Style) ###

The photograph shows an ESP-32-marked radio module, two rows of 15 header pins, a Micro-USB connector, and EN/BOOT buttons. The layout is consistent with the 30-pin DevKit V1 family; the exact board manufacturer, module variant, and flash capacity have not been verified.

#### Specifications ####

The following silicon specifications are the classic ESP32-WROOM-32 reference, not a readback from this board.

| Feature | Specification / observed hardware |
| --- | --- |
| Processor family | Classic ESP32; reference ESP32-WROOM-32 uses a dual-core 32-bit Xtensa LX6, up to 240 MHz |
| SRAM | 520 KB for the reference ESP32 |
| Flash | Reference ESP32-WROOM-32 has 4 MB SPI Flash; installed capacity unverified |
| Wireless | 2.4 GHz 802.11 b/g/n Wi-Fi; Bluetooth 4.2 Classic and BLE for the reference module |
| Logic voltage | 3.3 V; GPIO is not 5 V-tolerant |
| Headers | 30 pins total, including power and control pins; not 30 GPIOs |
| USB | Micro-USB; DevKit V1 uses a USB-to-UART bridge for programming and serial communication |
| Controls | EN/reset and BOOT buttons |
| Peripherals | GPIO, PWM, UART, SPI, I2C, I2S, ADC, DAC, and capacitive touch, subject to pin availability |

#### Capabilities ####

- Run standalone Wi-Fi/Bluetooth sensor, automation, and networked control projects.
- Read analog sensors, generate PWM, and communicate with displays and other modules.
- Use station/access-point Wi-Fi modes and low-power modes with appropriate firmware.
- Use the exposed GPIO34, GPIO35, VP/GPIO36, and VN/GPIO39 as inputs only.
- Prefer ADC1 inputs when Wi-Fi is active; classic ESP32 ADC2 access conflicts with Wi-Fi.

This is a separate programmable board, not the ESP32-S3 coprocessor on the UNO R4. Do not connect UNO 5 V outputs directly to its GPIO.

Sources: [Espressif ESP32-WROOM-32 datasheet](https://documentation.espressif.com/esp32-wroom-32_datasheet_en.pdf), [30-pin DevKit V1 layout and pin reference](https://mokxi.com/docs/boards/esp32-devkit).

#### Mechanical Data and CAD Sources ####

A published [30-pin DevKit V1 footprint with four mounting holes](https://github.com/blueteamvillage/btv_dc32_badge/blob/4fcc86fca9896648e6a95be87f5168b89175896e/eda/camera_badge/lib_fp/0_local.pretty/ESP32_DEVKIT_V1_W_MOUNTING.kicad_mod) provides actual coordinates, not dimensions inferred from the photograph. Its 30-pin/four-hole/Micro-USB layout is a candidate reference for this board. It is community CAD, not an exact manufacturer/revision match.

| Feature | Value extracted from the footprint |
| --- | --- |
| Body envelope on fabrication layer | 28.51 wide x 50.95 long |
| Mounting holes | Four, 3.0 diameter |
| Mounting-hole center spacing | 24.51 across x 46.95 along the board |
| Hole centers relative to body envelope | 2.0 from each adjacent edge |
| Header rows | Two rows of 15, 25.40 apart |
| Header pitch | 2.54 |
| First-to-last header-pin span | 35.56 (14 intervals) |

For a top view with Micro-USB at the bottom, origin at the lower-left body-envelope corner, X across the width, and Y toward the antenna:

| Mounting hole | X | Y | Diameter |
| --- | --- | --- | --- |
| USB end, left | 2.00 | 2.00 | 3.00 |
| USB end, right | 26.51 | 2.00 | 3.00 |
| Antenna end, left | 2.00 | 48.95 | 3.00 |
| Antenna end, right | 26.51 | 48.95 | 3.00 |

The same project includes an [associated ESP-32 v1 STEP model](https://github.com/blueteamvillage/btv_dc32_badge/blob/4fcc86fca9896648e6a95be87f5168b89175896e/eda/camera_badge/3d_models/ESP-32_v1.STEP). The footprint references it with offset `(-6.5, -6.5, -50.5)` and rotation `(0, 0, 180)`; these are KiCad model-placement settings, not physical board dimensions. The STEP geometry has not yet been imported or measured here.

The earlier 51.5 x 28.3 body dimensions and 22.86 header-row spacing reported by the Mokxi page conflict with this footprint. They are alternative references, not dimensions to combine in a single model. The selected footprint has 30 electrical pads plus four mounting holes; unrelated 36-/38-pin ESP32 footprints are not substitutes.

### ELEGOO Breadboard Power Supply ###

The photograph shows an ELEGOO-branded breadboard supply with a barrel jack labeled `Vin: 6.5V-9V`, a power switch, USB-A socket, and independent 3.3 V / OFF / 5 V rail-selection jumpers.

#### Specifications ####

| Feature | Specification |
| --- | --- |
| DC input | 6.5-9 V, as marked on the photographed board |
| Barrel connector | MB-V2 reference datasheet specifies a 5.5 mm x 2.1 mm plug; verify polarity on the actual unit before use |
| Outputs | Independently selectable 3.3 V, OFF, or 5 V for each breadboard rail output |
| Current | MB-V2 reference datasheet lists 700 mA maximum; not a verified continuous rating for this unit or a per-rail guarantee |
| Controls / indication | On/off switch and power indicator LED |
| Connections | Breadboard rail pins, auxiliary output headers, USB-A socket |

#### Capabilities ####

- Power breadboard circuits without using a microcontroller's onboard supply.
- Select different voltages for the two rail outputs, or disable either output.
- Provide power to an external device through USB-A on the documented MB-V2 design; that datasheet explicitly says not to use USB-A as its power input.

Check rail polarity and jumper positions before connecting a circuit. Available continuous current depends on input voltage, load, and regulator heating; do not assume the reference maximum is available continuously.

Source: [MB-V2 power-supply datasheet distributed in an archived ELEGOO starter kit](https://archive.org/download/ElegooStarterKit/elegoo.iso/Datasheet%2FELEGOO%20Uno%20Kit%20Breadboard%20Power%20Supply%20Module.pdf). The pictured board's exact revision is not confirmed, so reference specifications are distinguished from visible markings.

#### Mechanical Data and CAD Sources ####

| Source / board variant | Published mechanical data | CAD use |
| --- | --- | --- |
| MB-V2 datasheet in ELEGOO kit archive | 53.34 x 35.56 overall size; 5.5 x 2.1 barrel plug | ELEGOO-kit reference for initial footprint and connector access |
| [Components101 MB102 dimension drawing](https://components101.com/sites/default/files/inline-images/Breadboard-Power-Supply-Module-Dimensions.jpg) | 53 x 33 outline | Alternate board variant; not the same dimensions as the MB-V2 datasheet |
| [MB102 supplier listing](https://cb-electronics.com/products/bb-102-ps-module/) | 53 x 32 x 23 overall | Alternate variant's assembled-height reference, not an established ELEGOO height |
| [Community MB102 carrier footprint](https://github.com/kelu124/echomods/blob/2e80b2d0d743956e0805e5c5bc5b042d3942f017/doj/source/v2.0-kicad/footprint.pretty/mb102.kicad_mod) | Eight connection pins; 2.54 local pin pitch, rail-group centers 45.72 apart, fore/aft pin rows 10.16 apart | Published pin layout for the breadboard interface; its drawn 54 x 32 outline is another variant |

The photographed unit is supported by its breadboard pins; the electrical pads at its feet are not documented screw-mounting holes. Its barrel jack, switch, USB-A socket, and jumper access belong in the assembly envelope. The sources above do not establish an exact ELEGOO connector-position/height model, so the variant-specific data remain separate CAD references.

### Solderless Breadboard Assembly ###

#### Specifications and Measurements ####

| Feature | Specification / observation |
| --- | --- |
| Overall footprint | **145 mm x 165 mm**, measured by owner |
| Construction | Three side-by-side terminal sections with center channels and red/blue-marked power rails, visible in the photograph |
| Connection type | Reusable solderless sockets for component leads and jumper wires |
| Height, exact model, and contact count | Not verified |
| Rail continuity | Not verified; markings alone do not establish which rail segments are electrically connected |

#### Capabilities ####

- Assemble and rearrange prototype circuits without soldering.
- Mount through-hole components and header-equipped modules across terminal sections.
- Distribute supply and ground through the power rails after checking continuity and polarity.

Source: supplied hardware photographs and the owner's 145 mm x 165 mm measurement.

### ELEGOO UNO R4 WiFi Super Starter Kit ###

The photographed case identifies the kit as an ELEGOO UNO R4 WiFi Super Starter Kit. Its role is to supply learning components and storage for the workshop; the closed-case photograph does not establish which individual accessories are currently present.

The [official tutorial index](https://wiki.elegoo.com/en/oshw-getting-started-&-kits/uno-r4) provides lessons for the components below.

### Hardware ###

The following 39 entries and quantities come from [ELEGOO's official packing list](https://wiki.elegoo.com/en/oshw-getting-started-&-kits/UNO-R4-packinglist). These are the published kit contents, not a physical inventory of the photographed case. Quantities are included in the name column; grouped accessories follow ELEGOO's packaging.

Images are individually sourced component photographs and illustrations, not crops of the packing list. Image credits: ELEGOO, Arduino, SunFounder, Components101, Last Minute Engineers, iFuture Technology, Parallax, Electrokit, and Adafruit; see the [original image URLs](.github/images/hardware/sources.json). Generic component images are representative; branding, packaging, and board revisions may differ from the kit. The UNO image shows the **Arduino reference board**, not the ELEGOO-branded board; the transistor image shows a 2N2222-family reference, and the battery entry shows the snap connector.

| Name (quantity) | Image | Description of function |
| --- | --- | --- |
| UNO R4 WiFi board (1) | <img src=".github/images/hardware/uno-r4-wifi.png" alt="Arduino UNO R4 WiFi reference board, not the ELEGOO-branded version" width="120"> | Programmable controller that reads inputs, controls outputs, and supports wireless projects and its built-in LED matrix. |
| 0.96-inch OLED display module (1) | <img src=".github/images/hardware/oled-display.png" alt="OLED display module" width="120"> | Displays text, sensor readings, icons, and graphics. |
| GY-6500 module (1) | <img src=".github/images/hardware/gy-6500.png" alt="GY-6500 module" width="120"> | Measures acceleration and angular velocity for motion and orientation projects. |
| Breadboard power supply module (1) | <img src=".github/images/hardware/power-supply.png" alt="Breadboard power supply module" width="120"> | Supplies selectable 3.3 V or 5 V power to breadboard rails. |
| Ultrasonic sensor (1) | <img src=".github/images/hardware/ultrasonic-sensor.png" alt="Ultrasonic distance sensor" width="120"> | Estimates distance by timing the echo of an ultrasonic pulse. |
| ULN2003 stepper motor driver module (1) | <img src=".github/images/hardware/uln2003-driver.png" alt="ULN2003 stepper motor driver" width="120"> | Switches the stepper motor's coils in response to microcontroller signals. |
| IR receiver module (1) | <img src=".github/images/hardware/ir-receiver.png" alt="Infrared receiver module" width="120"> | Receives infrared commands from a compatible remote control. |
| IR emission module (1) | <img src=".github/images/hardware/ir-transmitter.png" alt="Infrared transmitter module" width="120"> | Transmits infrared signals for remote-control experiments. |
| SG90 servo motor (1) | <img src=".github/images/hardware/sg90-servo.png" alt="SG90 servo and horns" width="120"> | Moves its output shaft to a commanded angle for mechanisms and positioning projects. |
| 5 V relay (1) | <img src=".github/images/hardware/relay.png" alt="5 V relay module" width="120"> | Uses an electromagnet to open or close contacts that switch a separate circuit. |
| DHT11 temperature and humidity module (1) | <img src=".github/images/hardware/dht11.png" alt="DHT11 temperature and humidity module" width="120"> | Provides digital readings of ambient temperature and relative humidity. |
| Stepper motor (1) | <img src=".github/images/hardware/stepper-motor.png" alt="Stepper motor" width="120"> | Rotates in discrete steps for controlled movement, driven through the ULN2003 module. |
| Joystick module (1) | <img src=".github/images/hardware/joystick.png" alt="Joystick module" width="120"> | Provides two analog position inputs and a push-button input for directional control. |
| Active buzzer (1) | <img src=".github/images/hardware/active-buzzer.png" alt="Active buzzer" width="120"> | Produces a fixed tone when powered, useful for alerts and alarms. |
| Passive buzzer (1) | <img src=".github/images/hardware/passive-buzzer.png" alt="Passive buzzer" width="120"> | Produces tones from an externally generated waveform, allowing different pitches and melodies. |
| 74HC595 IC (1) | <img src=".github/images/hardware/74hc595.png" alt="74HC595 shift register" width="120"> | Converts serial data into eight parallel outputs to control more outputs using fewer GPIO pins. |
| L293D IC (1) | <img src=".github/images/hardware/l293d.png" alt="L293D motor driver" width="120"> | Drives motor current and allows bidirectional DC motor control using its H-bridges. |
| Tilt ball switch (1) | <img src=".github/images/hardware/tilt-switch.png" alt="SW-520D tilt ball switches" width="120"> | Opens or closes a contact as its internal ball moves when the switch is tilted. |
| RC522 RFID module (1) | <img src=".github/images/hardware/rc522-rfid.png" alt="RC522 RFID module and tags" width="120"> | Reads and writes compatible 13.56 MHz RFID tags for identification projects. |
| 830-tie-point breadboard (1) | <img src=".github/images/hardware/breadboard.png" alt="830-tie-point breadboard" width="120"> | Connects component leads and jumper wires for reusable, solderless circuit prototyping. |
| Membrane switch module / keypad (1) | <img src=".github/images/hardware/keypad.png" alt="4 by 4 membrane keypad" width="120"> | Provides a matrix of 16 keys for numeric entry, menus, and control inputs. |
| HC-SR501 PIR motion sensor module (1) | <img src=".github/images/hardware/pir-sensor.png" alt="HC-SR501 PIR motion sensor" width="120"> | Detects changes in infrared radiation associated with movement of people or other warm objects. |
| Female-to-male Dupont wires (10) | <img src=".github/images/hardware/dupont-wires.png" alt="Female-to-male Dupont wires" width="120"> | Connect male module headers to breadboard sockets or female board headers. |
| Breadboard jumper wires (65) | <img src=".github/images/hardware/jumper-wires.png" alt="Breadboard jumper wires" width="120"> | Make electrical connections between breadboard sockets and board headers. |
| USB-A to USB-C cable (1) | <img src=".github/images/hardware/usb-cable.png" alt="USB-A to USB-C cable" width="120"> | Connects the UNO R4 to a computer for programming, serial communication, and USB power. |
| Push button (1) | <img src=".github/images/hardware/button.png" alt="Momentary push button" width="120"> | Provides a momentary digital input while pressed. |
| 10 kOhm potentiometer (1) | <img src=".github/images/hardware/potentiometer.png" alt="10 kOhm potentiometer" width="120"> | Provides adjustable resistance; wired as a voltage divider, supplies an adjustable analog input. |
| Remote control (1) | <img src=".github/images/hardware/remote-control.png" alt="Infrared remote control" width="120"> | Sends button commands to the IR receiver for wireless control. |
| Four-digit seven-segment display (1) | <img src=".github/images/hardware/four-digit-display.png" alt="Four-digit seven-segment display" width="120"> | Displays multi-digit numbers for counters, clocks, and sensor readouts. |
| One-digit seven-segment display (1) | <img src=".github/images/hardware/one-digit-display.png" alt="One-digit seven-segment display" width="120"> | Displays a numeric digit using individually controlled LED segments. |
| Fan blade and 3-6 V DC motor (1 set) | <img src=".github/images/hardware/dc-motor-fan.png" alt="Fan blade and DC motor" width="120"> | Converts electrical energy into continuous rotation; the blade demonstrates fan and speed-control projects. |
| 9 V battery with snap-on connector clip (1 set) | <img src=".github/images/hardware/battery-connector.png" alt="9 V battery snap connector with barrel plug" width="120"> | Provides portable power through the battery clip and barrel-plug lead. |
| Resistors (120) | <img src=".github/images/hardware/resistors.png" alt="Assorted resistors" width="120"> | Limit current, divide voltages, and establish pull-up or pull-down levels. |
| LEDs (25) | <img src=".github/images/hardware/leds.png" alt="Assorted LEDs" width="120"> | Emit light for indicators and lighting experiments; use suitable current-limiting resistors. |
| Thermistor (1) | <img src=".github/images/hardware/thermistor.png" alt="Thermistor" width="120"> | Changes resistance with temperature for analog temperature-sensing experiments. |
| Rectifier diodes (2) | <img src=".github/images/hardware/diodes.png" alt="Rectifier diode" width="120"> | Conduct primarily in one direction; useful for rectification and suppressing inductive flyback in suitable circuits. |
| Photoresistors / photocells (2) | <img src=".github/images/hardware/photoresistors.png" alt="Photoresistor" width="120"> | Change resistance with light level for brightness sensing and light-activated circuits. |
| PN2222 NPN transistors (2) | <img src=".github/images/hardware/pn2222.png" alt="2N2222-family NPN transistor reference" width="120"> | Switch or amplify current, allowing a small control signal to operate a larger load within component ratings. |
| RGB LEDs (2) | <img src=".github/images/hardware/rgb-leds.png" alt="Four-lead RGB LED" width="120"> | Combine red, green, and blue light to create different colors with suitable current limiting. |

Case dimensions and individual accessory measurements remain unverified. The kit's listed 830-tie-point breadboard is not an identification of the separately measured workshop breadboard assembly.
