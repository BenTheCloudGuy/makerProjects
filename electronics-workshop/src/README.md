# UNO R4 WiFi example references

Each component slide in the [workshop teaching deck](../deck/electronics-workshop.pptx) points to a folder here. The folders link to ELEGOO's English lessons and official code downloads where available. If a part has no verified standalone example, its folder describes the closest applicable lesson or bench exercise.

## Class software setup

Both class workflows use the same Arduino sketches. Start with Arduino's built-in **Blink** example to check the board and USB data cable before wiring a circuit.

- **[Arduino IDE 2](https://docs.arduino.cc/tutorials/uno-r4-wifi/r4-wifi-getting-started/):** Install **Arduino UNO R4 Boards** in Boards Manager. Select **Arduino UNO R4 WiFi** and its port. Open the example, select **Verify**, then **Upload**. Use **Serial Monitor** for examples that print messages.
- **VS Code + [Arduino CLI](https://docs.arduino.cc/arduino-cli/getting-started/):** Open the sketch folder in VS Code. In its terminal, run `arduino-cli core update-index`, then `arduino-cli core install arduino:renesas_uno`. Run `arduino-cli board list` to identify the port and board ID (FQBN). Use `arduino-cli compile` and `arduino-cli upload` with that board ID and the sketch folder. For examples with serial output, use `arduino-cli monitor` with the port and the sketch's baud rate.

Extract each vendor archive and open its original `.ino` sketch. Use its stated libraries, pin mapping, and baud rate; some archives bundle UNO examples that still need to be checked against the R4 lesson before use. The [existing tilt-switch C++ reference](tilt_switch_sw520d/main.cpp) is unchanged; use the [official `.ino` download](tilt_switch_sw520d/README.md) for the Arduino workflow.

Disconnect every power source before changing wiring. Verify the actual part's pin labels, signal levels, and electrical ratings before powering a circuit.
