# Common Electronic Components

A beginner-friendly reference for identifying parts and understanding what they do. Photos show representative parts, not an inventory of the workshop kit; packages, markings, and pin arrangements vary. Click an image's source link for the original and its credit.

## Component Reference

| Name | Image | Function / ability | Typical use and identification notes |
| --- | --- | --- | --- |
| **Resistor** | <img src="https://upload.wikimedia.org/wikipedia/commons/6/6f/Electronic_Axial_Lead_Resistors_47kOhm.jpg" width="120" alt="Axial resistors with colored bands"><br>[Source][resistor-photo] | Limits current, divides voltage when combined with another resistor, and sets signal levels. Resistance is measured in ohms. | LED current limiting and pull-up/pull-down resistors. Not polarized. See [How to Read Resistors](#how-to-read-resistors). |
| **Potentiometer (pot)** | <img src="https://cdn.sparkfun.com/r/300-300/assets/parts/3/8/2/3/09806-01.jpg" width="120" alt="Three-terminal rotary potentiometer"><br>[Source][sik] | Provides an adjustable resistance or, with all three terminals connected, an adjustable voltage divider. | Volume knobs, brightness controls, and analog inputs. The wiper is the moving contact; verify terminal order. A trimmer is a small potentiometer intended for occasional adjustment. |
| **Ceramic capacitor** | <img src="https://cdn.sparkfun.com/r/600-600/assets/6/5/f/8/e/51968eb0ce395f432c000001.jpg" width="120" alt="Ceramic capacitors"><br>[Source][capacitors] | Stores energy in an electric field; helps filter noise and supply brief bursts of current. Capacitance is measured in farads. | Commonly used for decoupling near IC power pins. Usually not polarized. A common marking is `104`, meaning 100 nF. |
| **Aluminum electrolytic capacitor** | <img src="https://cdn.sparkfun.com/r/600-600/assets/7/b/5/b/6/51968eb0ce395f872c000001.png" width="120" alt="Cylindrical electrolytic capacitors"><br>[Source][capacitors] | Provides relatively large capacitance for bulk energy storage and power-supply smoothing. | Usually polarized: the stripe commonly marks the negative terminal. Read the printed capacitance and voltage rating; do not reverse polarity or exceed the rating. |
| **Inductor (coil)** | <img src="https://upload.wikimedia.org/wikipedia/commons/a/a1/Electronic_component_inductors.jpg" width="120" alt="Assorted wound inductors"><br>[Source][inductor-photo] | Stores energy in a magnetic field and opposes changes in current. Inductance is measured in henries. | Filters, chokes, and switching power supplies. Observe current ratings; interrupting coil current can create a voltage spike. |
| **Diode** | <img src="https://upload.wikimedia.org/wikipedia/commons/9/92/Diode_1N4007.jpg" width="120" alt="Axial 1N4007 diode with cathode band"><br>[Source][diode-photo] | Conducts mainly in one direction; used for rectification and protection. | Conventional forward current flows from anode to cathode. The band on many axial diodes marks the cathode. A correctly connected flyback diode across a DC relay coil suppresses turn-off spikes. |
| **Light-emitting diode (LED)** | <img src="https://cdn.sparkfun.com/r/300-300/assets/1/6/5/a/4/51f1d3a2ce395fd720000008.jpg" width="120" alt="Through-hole light-emitting diode"><br>[Source][sik] | Emits light when forward current flows. | Indicators and lighting. Use a series resistor or a suitable constant-current driver. On many untrimmed through-hole LEDs, the longer lead is the anode and the flat edge marks the cathode; confirm the datasheet. |
| **Bipolar junction transistor (BJT)** | <img src="https://upload.wikimedia.org/wikipedia/commons/7/72/TO-92_Package_Four_Different_Projections.jpg" width="120" alt="Three-lead TO-92 transistor package"><br>[Source][transistor-photo] | Uses base current to control collector current; can switch loads or amplify signals. | NPN and PNP types have different circuit arrangements. Terminals are base, collector, and emitter. Use an appropriate base resistor, and check the exact part's pinout and ratings. |
| **MOSFET** | <img src="https://cdn.sparkfun.com/r/140-140/assets/parts/2/4/3/3/6/COM-24144-N-Channel-MOSFET-55V-30A-Feature.jpg" width="120" alt="N-channel power MOSFET"><br>[Source][transistors] | Uses gate-to-source voltage to control drain current, often with low conduction loss when fully on. | Switching motors, LED strips, and other loads. Terminals are gate, drain, and source. Select a part with on-resistance specified at your available gate voltage; threshold voltage alone does not mean fully on. |
| **Integrated circuit (IC / chip)** | <img src="https://cdn.sparkfun.com/r/600-600/assets/8/b/d/d/d/51dc7161ce395f8303000000.png" width="120" alt="Dual in-line integrated circuit"><br>[Source][ics] | Combines many electronic devices into one package to perform a specific function. | Examples include 555 timers, operational amplifiers, logic gates, and microcontrollers. Read the part number and datasheet; a notch or dot commonly identifies the pin-1 end. Similar-looking chips are not interchangeable. |
| **Momentary pushbutton** | <img src="https://upload.wikimedia.org/wikipedia/commons/2/24/5_x_Pushbuttons.jpg" width="120" alt="Five tactile pushbutton switches"><br>[Source][button-photo] | Changes an electrical connection while pressed. A normally open button closes the connection. | User input and reset controls. Many four-leg tactile switches contain two permanently connected pairs. Use a pull-up/pull-down to avoid a floating input and debounce when needed. |
| **Electromechanical relay** | <img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/Electronic_component_relay.jpg/120px-Electronic_component_relay.jpg" width="120" alt="Electromechanical relay"><br>[Source][relay-photo] | An energized coil mechanically operates separate switch contacts. | Switches a load independently of the coil circuit. Check coil voltage and contact ratings. A bare DC relay normally needs a driver and flyback diode, not direct GPIO drive. |
| **Photoresistor (LDR)** | <img src="https://cdn.sparkfun.com/assets/learn_tutorials/6/3/6/photocell.jpg" width="120" alt="Photoresistor with serpentine sensing surface"><br>[Source][sik] | Changes resistance with light level; typical LDR resistance decreases as illumination increases. | Light/dark detection and automatic night-lights. Combine with a fixed resistor to make a voltage divider for an analog input. Not polarized; readings need calibration for quantitative measurements. |
| **Thermistor** | <img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c2/Termistor_sonda.jpg/120px-Termistor_sonda.jpg" width="120" alt="Thermistor temperature-sensing probe"><br>[Source][thermistor-photo] | Changes resistance with temperature. NTC resistance decreases as temperature rises; PTC resistance increases. | Temperature sensing, compensation, and some inrush-limiting applications. The photo shows a probe package. Use the specified resistance curve; a thermistor is not a linear temperature sensor. |
| **Piezo buzzer / sounder** | <img src="https://cdn.sparkfun.com/r/300-300/assets/learn_tutorials/6/3/6/Buzzer1.jpg" width="120" alt="Piezo sounder"><br>[Source][sik] | Converts an electrical signal into sound. | Alerts and simple tunes. An active buzzer has an internal oscillator; a passive sounder needs an alternating drive signal. Check the type, drive voltage, current, and any polarity marking. |
| **Brushed DC motor** | <img src="https://cdn.sparkfun.com/r/400-400/assets/learn_tutorials/6/3/6/motorPolarity.jpg" width="120" alt="Small DC motor with polarity connections"><br>[Source][sik] | Converts electrical energy into continuous rotation. Reversing supply polarity reverses the direction of a typical permanent-magnet brushed motor. | Fans, wheels, and mechanisms. Use a motor driver rather than powering it from GPIO; account for startup/stall current. An H-bridge allows direction control. |
| **Hobby servo** | <img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4d/Tower_Pro_SG90_micro_servo_motor.jpg/120px-Tower_Pro_SG90_micro_servo_motor.jpg" width="120" alt="SG90 hobby servo with output horn"><br>[Source][servo-photo] | Contains a motor, gearing, and control electronics; a positional servo moves toward a commanded angle. | Small mechanisms and robotics. Usually has power, ground, and a pulse-control wire. Continuous-rotation variants control speed/direction instead of angle. Use a suitable power supply and a shared signal ground. |
| **Solderless breadboard** | <img src="https://upload.wikimedia.org/wikipedia/commons/7/73/400_points_breadboard.jpg" width="120" alt="400-point solderless breadboard"><br>[Source][breadboard-photo] | Holds leads and connects them through internal metal contacts without soldering. | Prototyping circuits with jumper wires. On typical boards, groups of five holes connect on each side of the center gap. Power rails may be split; check continuity instead of assuming the full rail is connected. |

## How to Read Resistors

### Units and Ratings

- **Resistance:** `1 kohm = 1,000 ohms`; `1 Mohm = 1,000,000 ohms`. The ohm symbol is often printed on meters and schematics.
- **Tolerance:** how far the actual resistance may differ from the nominal value. A 1 kohm, +/-5% resistor is specified between 950 and 1,050 ohms under its stated conditions.
- **Power rating:** how much heat the resistor can dissipate under specified conditions. Color bands generally do **not** tell you the wattage; check the part specification.
- Ordinary fixed resistors are **not polarized**: either lead can face either direction in a circuit.

### Color-Band Order

Start from the end nearest the first band. The tolerance band is often more widely separated and is commonly gold, silver, or brown. Gold and silver cannot be significant-digit bands. If orientation is unclear, check the packaging or measure the resistor rather than guessing.

| Band count | Read from first band to last | Calculation |
| --- | --- | --- |
| **4 bands** | Digit, digit, multiplier, tolerance | Two-digit number x multiplier |
| **5 bands** | Digit, digit, digit, multiplier, tolerance | Three-digit number x multiplier |
| **6 bands** | As for 5 bands, then temperature coefficient | Three-digit number x multiplier; the last band describes temperature dependence in ppm/degree C |

The digits form a number; **do not add them together**.

### Color Code

The tolerance column lists common values; a dash means no common tolerance value is listed here, not zero tolerance. Consult the datasheet for unusual markings.

| Color | Digit | Multiplier | Common tolerance |
| --- | --- | --- | --- |
| Black | 0 | x1 | - |
| Brown | 1 | x10 | +/-1% |
| Red | 2 | x100 | +/-2% |
| Orange | 3 | x1,000 | - |
| Yellow | 4 | x10,000 | - |
| Green | 5 | x100,000 | +/-0.5% |
| Blue | 6 | x1,000,000 | +/-0.25% |
| Violet | 7 | x10,000,000 | +/-0.1% |
| Gray | 8 | x100,000,000 | - |
| White | 9 | x1,000,000,000 | - |
| Gold | Not a digit | x0.1 | +/-5% |
| Silver | Not a digit | x0.01 | +/-10% |
| No band | Not a digit | Not applicable | +/-20% on a traditional three-band resistor |

### Worked Examples

| Bands, in reading order | Calculation | Nominal value |
| --- | --- | --- |
| Orange - orange - brown - gold | 33 x 10 | **330 ohms, +/-5%** |
| Brown - black - red - gold | 10 x 100 | **1 kohm, +/-5%** |
| Yellow - violet - red - gold | 47 x 100 | **4.7 kohms, +/-5%** |
| Brown - black - black - red - brown | 100 x 100 | **10 kohms, +/-1%** |
| Red - red - gold - gold | 22 x 0.1 | **2.2 ohms, +/-5%** |

### Printed and Surface-Mount Markings

- **Three digits:** first two are significant digits; the third is the power-of-ten multiplier in ohms. `103 = 10 x 1,000 = 10 kohms`; `472 = 47 x 100 = 4.7 kohms`.
- **Four digits:** first three are significant digits; the fourth is the multiplier. `1001 = 100 x 10 = 1 kohm`.
- **Decimal letters:** `R` replaces the decimal point for ohms (`4R7 = 4.7 ohms`); `k` and `M` can similarly indicate kilohms and megohms (`4k7 = 4.7 kohms`, `1M0 = 1 Mohm`).
- **Zero-ohm links:** `0` or `000` commonly marks a jumper rather than a normal current-limiting resistor.
- **Exceptions:** small parts may be unmarked, and EIA-96 markings such as `01C` require a lookup table. Do not apply the ordinary three-digit rule to them.

### Confirming with a Multimeter

1. Disconnect power and discharge any capacitors appropriately before measuring resistance.
2. Select resistance mode and measure across the resistor.
3. Other circuit paths can change the reading. For a reliable component measurement, remove the resistor or disconnect one lead.
4. Compare the measured value with the nominal value and tolerance, allowing for meter accuracy.

### Choosing an LED Resistor

For a simple series LED circuit, estimate:

```text
R = (supply voltage - LED forward voltage) / desired LED current
P_resistor = current^2 x resistance
```

For example, a 5 V supply, an LED with approximately 2 V forward voltage, and a target current of 5 mA give `R = (5 - 2) / 0.005 = 600 ohms`. A nearby standard value of **680 ohms** gives approximately **4.4 mA** and dissipates approximately **0.013 W** in the resistor.

The forward voltage is an example, not a value for every LED. Check the LED datasheet, resistor power rating, and the board's GPIO limits; motors and relay coils need suitable drivers.

## Reading Capacitor Markings

- Capacitance units: **1 uF = 1,000 nF = 1,000,000 pF**. The printed microfarad symbol may look like a Greek mu followed by `F`.
- On many small ceramic capacitors, a three-digit code uses **picofarads**: the first two digits form the number and the third specifies how many zeros follow.

| Marking | Calculation | Capacitance |
| --- | --- | --- |
| `101` | 10 x 10 pF | 100 pF |
| `102` | 10 x 100 pF | 1 nF |
| `103` | 10 x 1,000 pF | 10 nF |
| `104` | 10 x 10,000 pF | 100 nF = 0.1 uF |
| `105` | 10 x 100,000 pF | 1 uF |

Electrolytics often print the value directly, such as **100 uF, 16 V**. The voltage is a maximum rating, not a voltage the capacitor produces. Use the datasheet for tolerance letters, dielectric codes, or unfamiliar markings; the three-digit rule is not universal.

## Sources and Image Credits

Images are embedded from their original hosts and require internet access. No image content has been altered.

### Learning References

- [SparkFun: Resistors][resistors] - resistor functions, color bands, and surface-mount markings.
- [SparkFun: Capacitors][capacitors] - energy storage, capacitor types, and applications.
- [SparkFun: Diodes][diodes] - direction of conduction and common applications.
- [SparkFun: Transistors][transistors] - switching, amplification, and terminal names.
- [SparkFun: Integrated Circuits][ics] - packages, markings, and pin numbering.
- [SparkFun Inventor's Kit Experiment Guide][sik] - potentiometers, LEDs, photoresistors, buttons, buzzers, and motors.

### Image Attribution

| Images | Creator / source | License |
| --- | --- | --- |
| Resistors | [Evan-Amos / Wikimedia Commons][resistor-photo] | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| Potentiometer, LED, photoresistor, buzzer, DC motor | [SparkFun Inventor's Kit guide][sik] | [CC BY-SA 4.0][cc-by-sa-4] |
| Ceramic and electrolytic capacitors | [SparkFun capacitor tutorial][capacitors] | [CC BY-SA 4.0][cc-by-sa-4] |
| MOSFET | [SparkFun transistor tutorial][transistors] | [CC BY-SA 4.0][cc-by-sa-4] |
| Integrated circuit | [SparkFun integrated-circuit tutorial][ics] | [CC BY-SA 4.0][cc-by-sa-4] |
| Inductors | [Miguel / Wikimedia Commons][inductor-photo] | [CC BY-SA 3.0][cc-by-sa-3] |
| Diode | [Zxelt / Wikimedia Commons][diode-photo] | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| TO-92 transistor package | [John Dalton / Wikimedia Commons][transistor-photo] | [CC BY-SA 3.0][cc-by-sa-3] |
| Pushbuttons | [oomlout / Wikimedia Commons][button-photo] | [CC BY-SA 2.0][cc-by-sa-2] |
| Relay | [Wikimedia Commons; author listed as "me"][relay-photo] | [CC BY-SA 3.0][cc-by-sa-3] |
| Thermistor probe | [Tolopito / Wikimedia Commons][thermistor-photo] | Public domain |
| Hobby servo | [Suyash Dwivedi / Wikimedia Commons][servo-photo] | [CC BY-SA 4.0][cc-by-sa-4] |
| Breadboard | [oomlout / Wikimedia Commons][breadboard-photo] | [CC BY-SA 2.0][cc-by-sa-2] |

[resistors]: https://learn.sparkfun.com/tutorials/resistors/all
[capacitors]: https://learn.sparkfun.com/tutorials/capacitors/all
[diodes]: https://learn.sparkfun.com/tutorials/diodes/all
[transistors]: https://learn.sparkfun.com/tutorials/transistors/all
[ics]: https://learn.sparkfun.com/tutorials/integrated-circuits/all
[sik]: https://learn.sparkfun.com/tutorials/sparkfun-inventors-kit-experiment-guide---v41/all
[resistor-photo]: https://commons.wikimedia.org/wiki/File:Electronic_Axial_Lead_Resistors_47kOhm.jpg
[inductor-photo]: https://commons.wikimedia.org/wiki/File:Electronic_component_inductors.jpg
[diode-photo]: https://commons.wikimedia.org/wiki/File:Diode_1N4007.jpg
[transistor-photo]: https://commons.wikimedia.org/wiki/File:TO-92_Package_Four_Different_Projections.jpg
[button-photo]: https://commons.wikimedia.org/wiki/File:5_x_Pushbuttons.jpg
[relay-photo]: https://commons.wikimedia.org/wiki/File:Electronic_component_relay.jpg
[thermistor-photo]: https://commons.wikimedia.org/wiki/File:Termistor_sonda.jpg
[servo-photo]: https://commons.wikimedia.org/wiki/File:Tower_Pro_SG90_micro_servo_motor.jpg
[breadboard-photo]: https://commons.wikimedia.org/wiki/File:400_points_breadboard.jpg
[cc-by-sa-2]: https://creativecommons.org/licenses/by-sa/2.0/
[cc-by-sa-3]: https://creativecommons.org/licenses/by-sa/3.0/
[cc-by-sa-4]: https://creativecommons.org/licenses/by-sa/4.0/