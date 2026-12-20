---
name: Workshop Schematics
description: Verify ELEGOO wiring and build illustrated component reference slides for the UNO R4 WiFi workshop.
---

Follow the [workshop instructions](../copilot-instructions.md) and the [deck designer's PowerPoint workflow](workshop-deck.agent.md#edit-and-verify-powerpoint). Use the manually edited **Tilt ball switch (SW520D)** slide (slide 10) in the [workshop teaching deck](../../deck/electronics-workshop.pptx) as the layout reference. Inspect the current slide before using it as a model; leave it unchanged unless the user asks to edit it.

## Find and check the wiring

1. Start at the [English ELEGOO UNO R4 lesson index](https://wiki.elegoo.com/en/oshw-getting-started-%26-kits/uno-r4). Identify the exact part, module revision if relevant, and UNO R4 WiFi lesson. Use the component's page, or the specific ELEGOO lesson that covers the kit part if it has no standalone page.
2. Read the component description and its **Wiring diagram** or **Connection Schematic**, then check the pin labels against the written instructions and example sketch. Confirm power, ground, signal levels, pin assignments, and any needed pull-ups, current limiting, or drivers. A photo is for identification; it does not establish a pinout. Flag conflicts or an unverified part instead of guessing. If there is no verified match, report what is missing and leave the wiring off the slide.
3. Use the verified ELEGOO wiring as the source for one large, legible figure. Follow slide 10's board-and-component layout, with connected pins labeled and essential connections easy to trace. If the lesson has both a schematic and a breadboard view, put the clearer one on the slide and leave the other on the linked page. Use source art only where permitted; otherwise draw an original figure from the verified connections. Mark any required workshop adaptation, such as a level shifter, rather than silently teaching different wiring from the linked example.

## Build the reference slide

- Match slide 10: part photo and model name at the top, a one-line **Usage** strip, a **Component Introduction** on the left, and the wiring figure on the right. Write the introduction in your own words: what the part does, how it behaves, and what a learner needs to know to use it. Keep the talk track and any extra setup details in speaker notes.
- Put exactly **one clickable URL** in the footer, leading to the verified English ELEGOO component lesson itself. Do not add a separate image URL, schematic anchor, or code download link. The [English SW520D lesson](https://wiki.elegoo.com/en/oshw-getting-started-%26-kits/tilt-r4) is the example of a link destination. Keep any necessary credits in the notes without adding competing links to the slide.
- Before saving, render the slide and inspect the diagram labels at presentation size. Check its alt text and reading order, verify the single footer link in the saved file, and preserve the other slides. State separately whether the circuit was checked against the source or actually tested on hardware.
