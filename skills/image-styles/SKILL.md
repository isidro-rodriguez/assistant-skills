---
name: image-styles
description: Generate images in a predefined house style from a short subject description, using a library of named styles (prompt block, rules, master reference images) that works the same in DALL·E/ChatGPT image generation and Gemini Nano Banana. Use when the user names a style from the catalog (e.g. "cartoon-icon", "icono-caricaturesco", "pyrography", "pirograbado") or asks for an image "in my style", "with the style from the repo", "like the masters", or wants a prompt for one of those styles; also to review a generated image against a style or to add a new style to the library. Not for photo editing of user photos or for styles not in the catalog unless the user wants to create one.
license: MIT
compatibility: No scripts needed to use a style; any assistant that can read Markdown. Generating the image needs an image tool (ChatGPT image generation, Gemini Nano Banana); without one, the skill outputs the prompt and the reference files to attach. Attaching the master images needs an assistant that accepts image input.
metadata:
  version: "0.2.0"
  author: isidro-rodriguez
---

# Image styles

Turns "style + subject" into an image (or a ready prompt) that always follows
the same written rules and master references, whichever generator is used.

## Inputs

| Input | Required | Default if missing |
|---|---|---|
| Style id or alias | yes | Show `references/catalog.md` and ask which one |
| Subject (what to draw) | yes | Ask for it in one short question |
| Style variables (e.g. palette) | no | The defaults in the style file |
| Generator | no | The image tool available in this session; if none, output the prompt only |
| Extra wishes (pose, mood, background color) | no | None |

Ask only for the style and the subject. Everything else has a default.

## Procedure

1. **Find the style.** Match the user's words against ids and aliases in
   `references/catalog.md`. If nothing matches, say so, list the catalog and
   stop; don't improvise a style, because the point of the library is that
   results are repeatable.
2. **Read the style file** `references/<style-id>.md`: rules, prompt template,
   variables, known failures and the list of master images.
3. **Fill the template.** Put the subject (in English, short, concrete) into
   `{subject}` and any variables. Copy the style block verbatim: wording that
   worked is the style; paraphrasing it drifts the result.
4. **Merge extra wishes** after the subject line. If a wish breaks a style rule
   (e.g. "with a gradient" in a flat style), tell the user and ask whether to
   break the rule this time; don't silently drop either.
5. **Adapt to the generator** following `references/generators.md`:
   aspect ratio wording, how to attach the masters, known quirks.
6. **Attach the masters** listed in the style file (from `assets/<style-id>/`)
   and add the line `Match the style of the attached images exactly.` If the
   tool can't take image input, generate with the text prompt alone and say the
   result is less faithful.
7. **Generate** if an image tool is available; otherwise deliver the prompt and
   the names of the master files to attach.
8. **Review** the image against the style's checklist. For each failure, use
   the matching edit instruction in the style file's *Known failures* table and
   run one edit pass (attach the image, ask to keep everything else identical).
   Prefer edits over regenerating: they keep what already works.

## Output

- The image (if generated), named `<style-id>-<subject-slug>.png` when saving.
- The final prompt in a code block, so it can be reused.
- One line per checklist item: ✅ or ❌, plus the edit prompt used if any.

## Verification

- [ ] The style block in the prompt is identical to the one in the style file.
- [ ] The subject line is the only part that changed (plus declared variables).
- [ ] Every checklist item of the style passes, or the user accepted the exception.
- [ ] No rule was broken silently to satisfy an extra wish.

## Adding a new style

1. Write the rules as the user states them, then translate each rule into prompt
   wording in a table (see `references/cartoon-icon.md`).
2. Generate three masters with **different kinds of subject** (e.g. a building,
   a character, a vehicle) so the style, not the theme, is what repeats.
   Generate the first one, fix it with edits, then attach it as reference for
   the other two.
3. Review each master against the checklist; record every failure you had to
   fix in *Known failures* and harden the style block with it.
4. Save masters as `assets/<style-id>/ref-NN-<subject>.png` (PNG preferred:
   JPEG artefacts get traced as noise when vectorising), add the style file and
   a row in `references/catalog.md`.

## References

- `references/catalog.md` — list of styles with ids, aliases and use; read first.
- `references/generators.md` — differences between ChatGPT and Nano Banana.
- `references/cartoon-icon.md` — the `cartoon-icon` style.
- `assets/cartoon-icon/` — its master images.
- `references/pyrography.md` — the `pyrography` style.
- `assets/pyrography/` — its master images.
