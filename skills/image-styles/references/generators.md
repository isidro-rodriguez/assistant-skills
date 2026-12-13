# Generators

The style files are written to work in both generators. Apply these notes when
building the final prompt.

| Topic | ChatGPT (DALL·E / GPT image) | Gemini (Nano Banana) |
|---|---|---|
| Aspect ratio | Say `square 1:1`; ask for 1024×1024 if the tool offers sizes | Say `square 1:1 format`; pick 1:1 if the interface offers it |
| Master images | Attach them in the chat message | Attach them in the chat message; it follows image references closely |
| Edits | Attach the image and describe the change; may redraw more than asked | Strong at targeted edits ("keep everything else identical") |
| Common drift | Adds white margins or an app-style rounded tile | Adds glossy highlights, shading and cast shadows |
| Zoom/scale edits | Regenerate with an explicit size ("fills 90% of the canvas height") | Often ignores "zoom in" in edits; regenerate instead |
| Download | Save as PNG | Save as PNG if offered |

## Knowledge files are not image input

In a Custom GPT or a Gem, the masters uploaded as knowledge files can be read,
but the image tool may not receive them as visual references. If you cannot
attach them to the generation yourself, ask the user to attach the master files
to the message, then generate.
