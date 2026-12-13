# Digital Multimeter: Demonstration and How-to Guide

[Back to the workshop plan](plan.md)

## Goal

Learn to select the correct mode, connect the probes, take a measurement, and explain the result. No code is required.

This guide covers low-voltage DC breadboard circuits only. Do not use wall outlets, mains-powered equipment internals, or high-energy batteries for these exercises.

The [workshop multimeter product link](https://www.amazon.com/dp/B0F5Q4FSLH) is recorded in the plan, but its exact controls, socket labels, ranges, and fuse ratings have not been verified here. Before teaching, check the supplied manual and actual meter. The labels below describe common conventions, not model-specific instructions.

## Materials and Instructor Preparation

- Digital multimeter with intact probes and the manufacturer's manual.
- Breadboard, jumper wires, pushbutton, and a loose 1 kohm resistor, preferably +/-5%.
- A single AA alkaline cell in a holder for voltage practice.
- Variable DC PSU for the optional current demonstration.

Before the session:

1. Inspect the meter, probe insulation, and connectors. Do not use damaged equipment.
2. Identify the actual sockets and how to select DC voltage, resistance, continuity, and DC current. Check whether a select/function button changes modes.
3. Check probe and meter limits, current-input fuse ratings, and any current-measurement time limits. Do not assume every current socket is fused.
4. Rehearse the exercises and confirm the resistor's value and power rating.
5. Keep circuits disconnected from USB, batteries, and the PSU during wiring changes. Turning off one source is not enough if another is connected.

## Demonstration Plan

Suggested duration: 35 minutes, plus an optional 10-minute instructor-led current demonstration.

| Time | Instructor demonstration | Participant activity / check |
| --- | --- | --- |
| 5 minutes | Identify the display, dial, function button, sockets, and probe tips. Explain the connection rules below. | Point out COM and the voltage/resistance socket; select DC voltage. |
| 8 minutes | Touch the probes together in continuity mode, then map a disconnected breadboard and test a button. | Find connected and unconnected holes; explain the readings. |
| 7 minutes | Measure a loose 1 kohm resistor and compare with its bands and tolerance. | Measure a resistor and report the value with units. |
| 7 minutes | Measure an AA cell in DC voltage mode; reverse the probes. | Explain the sign and why voltage is measured across two points. |
| 8 minutes | Troubleshoot an unpowered breadboard connection and an incorrect meter setting. | Correct the setup before connecting a source; describe a safe measurement sequence. |
| Optional: 10 minutes | Measure current through a 1 kohm resistor using a current-limited PSU. | Sketch the series connection and predict the current before the instructor enables output. |

Never demonstrate an unsafe connection while powered. Use a disconnected circuit or a drawing to discuss mistakes.

## The Three Connection Rules

| Measurement | Circuit power | Probe connection |
| --- | --- | --- |
| Continuity or resistance | All power disconnected; capacitors safely discharged | Across the connection or isolated component |
| DC voltage | Powered when taking the reading | In parallel: across two points |
| DC current | Power off to insert or remove the meter; on only for the reading | In series: open the circuit and insert the meter into the path |

**Never connect a meter configured for current directly across a battery or PSU. That creates a short circuit through the meter.**

Before every measurement, say: **mode, sockets, range, connection, power state**.

## 1. Get to Know the Meter

- **COM:** the black probe normally stays here.
- **Voltage/resistance socket:** commonly marked with `V` and an ohm symbol; use the red probe here for voltage, resistance, and usually continuity.
- **Current sockets:** may be marked `mA`, `uA`, or `A`. Use only the socket and range permitted by the manual for the expected current.
- **DC voltage:** often marked `V` with a solid line above a dashed line. AC voltage commonly uses a wavy line; it is not the mode for these exercises.
- **Resistance:** marked with the ohm symbol.
- **Continuity:** commonly uses a sound-wave symbol and may share a dial position with diode testing.
- **Range:** auto-ranging selects a range, not necessarily the measurement function. On a manual-ranging meter, start above the expected value; if unknown, start at the highest appropriate range within the meter's limits.

Keep fingers behind the probe guards. Secure the circuit so probe tips cannot slip and bridge adjacent connections. Turn power off before changing modes, sockets, or wiring.

## 2. Continuity: Are These Points Connected?

### Demonstrate

1. Disconnect every power source from the breadboard.
2. Put black in COM and red in the manual's voltage/resistance/continuity socket.
3. Select continuity mode, using the function button if required.
4. Hold the probe tips apart, then touch them together.
5. Place the probes in different breadboard holes to map the connected groups, center gap, and power rails.
6. Test a pushbutton without power: compare its contacts released and pressed.

### Interpret

- Touching probes should show low resistance and usually a beep.
- Separated probes commonly show `OL` or another open-circuit indication.
- A beep means resistance is below the meter's continuity threshold, not necessarily zero ohms.
- Four-leg buttons often have permanently connected pairs; find the pair whose connection changes when pressed.
- Breadboard rails may be split. Record the connections you actually measure rather than relying on colored markings.

**Participant check:** identify two connected holes and two unconnected holes, then show which button contacts change state.

## 3. Resistance: What Value Is This Resistor?

### Demonstrate

1. Use a loose resistor, disconnected from any circuit.
2. Keep black in COM and red in the voltage/resistance socket.
3. Select resistance mode and an appropriate range.
4. Touch one probe to each resistor lead. Avoid touching both metal leads with your fingers while measuring.
5. Wait for a stable reading and note its units: ohms, kohms, or Mohms.
6. Compare the result with the color bands and tolerance.

### Interpret

- A 1 kohm, +/-5% resistor has a nominal tolerance interval of 950-1,050 ohms; allow for meter accuracy when comparing.
- `OL` can mean an open connection or a value above the selected range. Check probe contact and range before declaring a component faulty.
- Measuring a resistor in a circuit can include other paths. Disconnect at least one lead for an isolated reading.
- Resistance measurements must not be made on powered circuits.

See [How to Read Resistors](../docs/components.md#how-to-read-resistors).

**Participant check:** report the resistor value with units and explain whether it is consistent with the marked tolerance.

## 4. DC Voltage: What Is the Difference Between These Points?

### Demonstrate

1. With the probes away from the cell, confirm black is in COM and red is in the voltage socket.
2. Select DC voltage. For a manual-ranging meter, choose a range above the cell's expected voltage.
3. Put the black probe on the AA cell's negative terminal and red on positive. Do not bridge the terminals with metal.
4. Read and record the voltage. A nominal 1.5 V cell does not have to measure exactly 1.500 V.
5. Reverse the probes and observe the sign.
6. Remove the probes after measuring.

### Interpret

- The meter reports the red probe's voltage relative to the black probe.
- A negative sign usually means the red probe is at a lower potential than black; it does not by itself mean the cell is faulty.
- Voltage is measured **across** two points. You do not open the circuit to insert the meter.
- A near-zero reading may mean equal potentials, poor contact, or an incorrect setup. Check before drawing a conclusion.

**Participant check:** measure the cell in both directions and explain the sign change.

## 5. Optional: DC Current Through a Resistor

Use this as an instructor-led exercise after learners understand the other modes. Skip it if the meter manual, current-input protection, or PSU controls are not confirmed.

### Circuit and Expected Result

Use a 1 kohm resistor rated at least 0.25 W and a PSU set to 5.0 V with a 10 mA current limit. Follow the PSU manual to set the limit; do not improvise a short-circuit procedure.

```text
PSU + --> meter red/current input --> meter COM --> 1 kohm resistor --> PSU -
```

By Ohm's law, the ideal current is `I = V / R = 5 / 1000 = 0.005 A`, or **5 mA**. Ideal resistor dissipation is `P = V^2 / R = 0.025 W`. Actual readings can differ because of resistor tolerance, supply accuracy, and the meter's burden voltage.

### Demonstrate

1. Leave PSU output off and disconnected from the circuit. Confirm no other source is connected.
2. Set the PSU voltage and current limit according to its manual.
3. Put black in COM. Put red in the manual-approved current socket and select a DC current range that safely covers 5 mA. If the starting range is coarse, power off before changing it.
4. Wire the series circuit shown above. The resistor must remain in the path.
5. Have a second person check the wiring, mode, sockets, and range.
6. Enable the output briefly and read the current with its units.
7. Disable output immediately if the PSU unexpectedly enters constant-current mode, the reading is unexpected, or a connection heats up. Disconnect power before investigating.
8. Disable output and disconnect the circuit before removing the meter.
9. **Return the red probe to the voltage/resistance socket and select DC voltage.**

**Participant check:** explain why the current connection differs from the voltage connection and why the red probe must be moved back afterward.

## Troubleshooting Practice

| Observation | Checks |
| --- | --- |
| No continuity beep | Verify the selected function, probe contact, and breadboard grouping. Check the display too; the beep threshold varies by meter. |
| Resistance is lower than expected | Disconnect power and isolate the resistor from parallel paths. Confirm units. |
| `OL` on the display | Interpret it for the selected mode using the manual; check contact and range. It is not a universal fault message. |
| Negative DC voltage | Check which point each probe touches and whether the polarity is reversed. |
| Voltage stays near zero | Check mode, sockets, range, contacts, and whether the source is enabled. |
| Current reads zero | Turn off and disconnect power first; check the series path, socket, range, and fuse as directed by the manual. Never bypass a fuse. |

## Completion Check

Each participant should be able to:

- Select the correct mode and probe sockets before connecting.
- Map an unpowered breadboard connection using continuity.
- Measure a loose resistor and state the result with units.
- Measure a cell's DC voltage and explain its polarity.
- Explain: voltage is measured in parallel; current is measured in series; resistance and continuity require power disconnected.
- Leave the meter with the red probe in the voltage/resistance socket.
