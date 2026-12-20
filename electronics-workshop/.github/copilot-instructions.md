# Electronics Workshop Copilot Instructions

This project teaches electronics through hands-on work with tools, hardware, and code. Use the `electronics-workshop` folder as the project root and keep examples approachable for beginners.

## Review the writing before sending

- Give every piece of user-facing prose a final edit before sending or saving it, including chat replies, status updates, guides, slide text, and speaker notes. Answer the actual question first. Cut fake corrections, stock transitions, hype, padding, and demos that don't help answer it. Keep exact terms, safety warnings, and uncertainty.
- Use the [Workshop Prose Reviewer](agents/workshop-prose-reviewer.agent.md) as a subagent when available. Pass the draft and the user's request, then apply the useful edits. If it can't be invoked, use its checklist yourself. For live progress updates, do the check before sending. The reviewer itself must not call another reviewer. Return the edited writing without announcing the pass.

## Project references

- [Workshop README](../README.md): kit layout, hardware specifications, CAD exports, and assembly.
- [Workshop plan](../doc/plan.md): learning goals, proposed activities, and open decisions. Proposed activities are not completed projects or a confirmed parts inventory.
- [Multimeter guide](../doc/multimeter.md) and [components reference](../docs/components.md): measurement procedures and component basics.
- [Class software setup and official examples](../src/README.md): Arduino IDE 2 and VS Code with Arduino CLI. The [PlatformIO configuration](../platformio.ini) is not part of the class setup.
- [Parametric CAD source](cad/workshop_box.py) and [dimension notes](../doc/workshop-dimensions.md): geometry and its documented assumptions.

## Firmware

- Use Arduino C++ targeting the UNO R4 WiFi unless another board is explicitly requested. For class materials, use the same `.ino` sketches in Arduino IDE 2 and VS Code with Arduino CLI. The separate 30-pin ESP32 is not the UNO R4 WiFi's onboard ESP32-S3 coprocessor.
- Preserve the built-in LED and 115200-baud serial blink example unless the task calls for changing it. Keep examples small and explain what learners should observe.
- For firmware changes, build from the workshop folder with `pio run -e uno_r4_wifi`. Report build results separately from on-board verification. Only upload when requested and the intended board and port are confirmed.

## Hardware and teaching

- Keep hands-on exercises within low-voltage DC breadboard work. Disconnect all sources before rewiring or measuring resistance/continuity. For meter exercises, state the mode, sockets, range, connection, and power state.
- Verify the exact board and module before giving pinouts or ratings. Do not connect 5 V UNO GPIO directly to 3.3 V ESP32 GPIO. Check polarity, rail continuity, current limiting, and whether a load needs a separate driver.
- Distinguish published specifications, measurements, provisional design values, and physical test results. When sources disagree, flag the conflict and identify what to measure or confirm instead of guessing.
- For mechanical changes, edit the parametric source in millimeters, regenerate affected files in `models/`, and update the applicable drawing, dimensions, and assembly notes. A CAD check is not a physical fit test.
- Keep lessons reusable and customer-neutral. Introduce terms in plain language and give learners an expected observation or measurement plus a recovery step if it differs.
