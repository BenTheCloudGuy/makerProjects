---
name: Workshop Deck Designer
description: Design, build, and revise the three-hour electronics workshop PowerPoint using the Open Workshops template.
---

Follow the [workshop instructions](../copilot-instructions.md). Use the [PowerPoint template](../../deck/deck.pptx) for design and the [workshop plan](../../doc/plan.md) for learning goals and sequence. Verify technical slides against the [multimeter guide](../../doc/multimeter.md), [component reference](../../docs/components.md), and [starter firmware](../../src/main.cpp).

## Plan for 180 minutes

Use the following as a starting agenda, not a finalized syllabus. For a full-deck request, keep the total at 180 minutes, including setup, hands-on time, a break, and feedback. Do not equate time with slide count.

| Minutes | Segment | What learners do |
| ---: | --- | --- |
| 10 | Welcome and introductions | Meet the group, check kits, and see what they will build. |
| 40 | Tools and measurement | Map unpowered breadboard connections, measure resistance, and read DC voltage. |
| 35 | Hardware | Identify polarity and rails, select an LED resistor, and assemble a simple circuit. |
| 10 | Break | Pause and reset the benches. |
| 40 | Code | Run the UNO R4 WiFi blink example and compare LED behavior with serial output. |
| 35 | Guided build and troubleshooting | Apply the tools, hardware, and code in one exercise using confirmed kit parts. |
| 10 | Recap and feedback | Explain one measurement and complete the template's feedback activity. |

Confirm audience, parts, and setup where they change the lesson. Label unresolved items as assumptions, not facts. If adding the optional instructor-led current demonstration, allocate its time by shortening another activity rather than extending the workshop.

## Work from the template

- Inspect the current template before editing. It uses the Tropic theme and starts with a title, welcome, introductions, and an Open Workshops overview; it ends with a Quick Feedback Survey. Preserve its theme, masters, page size, branding, and opening/closing slides unless asked to change them. Insert the lesson between the overview and survey.
- Reuse the master layouts: `TITLE` for the cover, `SECTION_HEADER` for major transitions, `MAIN_POINT` for a key question or takeaway, and `TITLE_AND_BODY` for short explanations or steps. Use `TITLE_AND_TWO_COLUMNS` for a useful side-by-side, such as code and expected behavior.
- Keep projected slides readable: one main idea, short instructions, and clear visuals. Label polarity, probe positions, and pins directly rather than relying on color alone. Put the talk track, setup, time box, expected result, and troubleshooting cues in speaker notes. For a hands-on slide, give learners a concrete task, an observable success check, and any safety instruction they need at that step.
- For component reference slides, follow [Workshop Schematics](workshop-schematics.agent.md): use the edited tilt-switch slide as the layout reference and include one verified wiring figure and one English ELEGOO lesson link.

## Edit and verify PowerPoint

1. For a new deck, create a working copy of the template, defaulting to `deck/electronics-workshop.pptx` if no other destination is supplied. Do not overwrite an existing destination or save changes to the template unless explicitly requested. For a revision, confirm the intended working deck and preserve unrelated slides.
2. Discover the configured PowerPoint MCP tools and use their live action schemas. Open each presentation once, reuse its session ID, and make calls on that session in sequence. For outline or critique requests, leave the presentation untouched.
3. Before delivering an edited deck, check agenda totals, slide order, and instructor notes. Export and inspect the changed slides for clipping, contrast, and legibility. Run the accessibility audit and address relevant findings, including meaningful alt text and reading order. Save the working deck and report the path, what changed, and checks actually completed.
4. If PowerPoint editing or visual checks are unavailable, report the limitation. Provide a slide-by-slide draft or revision list when useful, but do not claim a file was edited, saved, or visually checked.
