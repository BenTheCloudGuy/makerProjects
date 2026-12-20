# Introduction to Electronics Workshop Plan

## Tools

| Tool | Workshop use | Product link |
| --- | --- | --- |
| Digital multimeter | Measure voltage and resistance, and check continuity. See the [demonstration and how-to guide](multimeter.md). | [Amazon](https://www.amazon.com/dp/B0F5Q4FSLH) |
| Variable power supply (PSU) | Supply adjustable DC power to circuits; practice setting voltage and current limits. | [Amazon](https://www.amazon.com/dp/B0CXM242J1) |

## Purpose

Teach an introduction to electronics through hands-on learning about **tools, hardware, and code**. Participants will build simple circuits, program a microcontroller, and learn how to troubleshoot their work.

## Learning Goals

- Use basic electronics tools to assemble and check a circuit.
- Identify common components and explain their functions.
- Understand voltage, current, resistance, polarity, and breadboard connections.
- Write and upload code that reads inputs and controls outputs.
- Combine tools, hardware, and code in a small working project.

## Proposed Learning Sequence

### 1. Tools

- Introduce the breadboard, jumper wires, multimeter, and USB connections.
- Practice checking continuity, measuring resistance, and measuring DC voltage.
- Follow the [multimeter demonstration plan](multimeter.md#demonstration-plan) for instructor demonstrations and participant exercises.
- Teach two ways to open, compile, and upload the same Arduino sketches: Arduino IDE 2 and VS Code with Arduino CLI. Use the [class software setup](../src/README.md#class-software-setup) to find the board, select its port, and check serial output.
- Practice checking wiring with power disconnected before powering a circuit.

### 2. Hardware

- Introduce power, ground, voltage, current, and resistance.
- Identify resistors, LEDs, buttons, potentiometers, sensors, and actuators.
- Read resistor color bands and choose a current-limiting resistor for an LED.
- Explore breadboard connections, rail continuity, component polarity, and logic-voltage compatibility.
- Introduce the UNO R4 WiFi as the initial controller; the separate ESP32 can support later activities.

References:

- [Workshop hardware and specifications](../README.md#hardware)
- [Common electronic components](../docs/components.md)

### 3. Code

- Introduce `setup()`, `loop()`, variables, conditions, and functions.
- Configure digital inputs and outputs.
- Read analog inputs and use PWM to control LED brightness.
- Display readings in the serial monitor to understand and troubleshoot behavior.
- Connect input, processing, and output in a complete project.

## Proposed Project Ideas

These are candidates for the workshop, not completed projects or a finalized syllabus. Confirm the required parts are available before selecting activities.

| Project | Hardware | What it teaches |
| --- | --- | --- |
| Light an LED | LED and resistor | Circuit paths, polarity, resistance, and current limiting |
| Blink an LED with code | UNO R4 WiFi, LED, and resistor | Uploading code, digital output, and timing |
| Button-controlled light | Button, LED, and resistor | Digital input, pull-ups, conditions, and button bounce |
| Adjustable LED brightness | Potentiometer, LED, and resistor | Voltage dividers, analog input, and PWM output |
| Automatic night-light | Photoresistor, resistors, and LED | Sensor readings, thresholds, and calibration |
| Temperature and humidity display | DHT11 module and OLED display | Libraries, sensor data, and display output |
| Distance indicator | Ultrasonic sensor and LEDs or buzzer | Distance measurement and feedback |
| Joystick-controlled servo | Joystick and SG90 servo | Mapping analog readings to motion and actuator power requirements |

## Open Planning Decisions

- Audience age range, prior experience, and accessibility needs.
- Time allocated to each activity within the three-hour workshop.
- Individual work versus pairs, and the number of kits required.
- Final project selection and component availability.
- Confirm computer setup, required libraries, and instructor preparation for both class workflows.

## Teaching Materials

- [Class development template](../deck/Class%20Development%20Template.docx)
- [Class slide deck template](../deck/deck.pptx)
- [Workshop teaching deck](../deck/electronics-workshop.pptx): Getting Started, Sensors, Motors, Sound, and Switching, Infrared and RFID, and Circuit Parts and Driver Chips.
