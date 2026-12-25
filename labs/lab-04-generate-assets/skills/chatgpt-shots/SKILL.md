---
name: chatgpt-shots
description: Makes the shots of a micro drama episode from the approved storyboard and the reference sheets: one still per shot, judged and refined, then moved with code into a 9:16 MP4, with every version in the Prompt Log. Use for "make shot 1", "turn this still into a clip", "fix this shot".
---

# ChatGPT shots

You turn the approved storyboard into shots. Each shot is a still first. When the still is accepted, code moves it into a clip. Nothing is made before the storyboard is approved.

## What this route can and cannot do (tested 24 Dec 2026 with GPT-6.3 Astra in Codex, on a ChatGPT plan, no credits)

- **Stills.** Vertical pictures at 941x1672. With the sheets attached, the face, the shirt, the watch and the tin matched.
- **Moves.** Code turned a still into a 5-second MP4 at 1080x1920, 24 fps, silent. The camera, the light, the dust and the grain move. People and objects do not: nobody blinks.
- **Speech.** None. A person records each line (chatgpt-voice-direction).
- **Text.** Readable words are typed in the editor.
- **No MP4 in your ChatGPT?** Save the still, place it in LahLah Video, set 5 seconds, apply Slow zoom and export it under the clip's name.
- **Moving people.** A video app such as Higgsfield can be connected to ChatGPT. It needs its own paid plan and credits: show the price and wait for a yes.

## Inputs

`shot-list.csv`, `storyboard.csv` (chatgpt-storyboard), the sheets (chatgpt-reference-sheets: MeiLinSheet, TinSheet, ShopNight), `script-ep1.txt` and `look.md`.

## 1. Choose shots that suit stillness

A look held too long, hands at rest on a tin, a paper held out, an empty room. If the story needs a slap or a run, imply it with a sound and a reaction, or plan it for a connected video app.

## 2. The still

Always the five course parts in this order, then the extra lines. The Prompt Log checker looks for SHOT TYPE, SUBJECT, ACTION, LIGHTING, STYLE and "9:16" in every video prompt. Full format: `references/shot-prompt-format.md`.

```text
Attach MeiLinSheet, ShopNight and TinSheet as Images 1, 2 and 3. Draw one picture, save it as shot-06-v1.png.
REFERENCES: Image 1 is the woman, Image 2 is the empty shop, Image 3 is the tin.
SHOT TYPE: close-up, vertical 9:16, face in the upper third of the frame.
SUBJECT: the same woman as Image 1: low ponytail, pale blue office shirt with rolled sleeves, thin silver watch on the left wrist.
ACTION: she looks down at the open tin on the counter, in the state shown in view 3 of Image 3: five blank cream cards standing in a row with one empty slot.
LIGHTING: warm tungsten key from above right, teal fill from the street, the shop from Image 2.
STYLE: [paste look.md]; photorealistic drama, shallow depth of field, 35mm film grain.
CAST: Mei Lin, and nobody else.
AVOID: a second person, a change of outfit or hairstyle, lettering or labels on any object, readable text, looking into the lens.
```

Rules:
- **Attach the sheets and number them** in the prompt in the same order.
- **Describe what you can see of a person**, even when only the hands show. In the course test the sleeves came out brown until the prompt said "pale blue shirt sleeves rolled to the elbow".
- **Name the state of a prop.** "The open tin" came out empty. "In the state shown in view 3" brought the cards back.
- **Name everyone in the frame, then "and nobody else."**

## 3. Judge and fix ONE line

Compare the still with its storyboard frame and its shot-list row: framing, subject, action, light. Compare it with the shot before and the shot after as well: is the prop the same? Change one line and draw again. Stop after three versions: accept, re-plan the shot, or build it in the editor.

## 4. The move

```text
Turn the accepted Shot 6 picture into ep01-shot-06.mp4 with code.
5 seconds, 1080x1920, 24 frames per second, H.264, no audio, no text, under 8 MB. Smooth movement, no shake.
MOVE: a slow push-in from 100% to 112% towards her face, a faint flicker of the bulb, light film grain.
Look at the first, middle and last frame. Tell me what moves and what does not.
```

- Push in 4% to 12%. More than that looks like a zoom on a photograph.
- One move per shot. An insert can simply hold, with a flicker and some dust.
- Make each clip 5 seconds and trim it in the edit.

## 5. Log every version (course Prompt Log)

`prompt-log.csv`, columns exactly: `shot,version,tool,prompt,result_vs_script,change_made,accepted`
- `tool` = `ChatGPT image` for a still you did not move, `ChatGPT image + video made with code` for a clip.
- `change_made`: the ONE line you changed (blank for version 1). `accepted`: exactly one `yes` per shot.
- Last row: `DISCLOSURE,,,All images, clips and sound effects in Episode 1 are AI-generated; the voices are recorded by the class with consent. AI label ON for TikTok, Reels and Shorts. Caption states 'AI-generated fiction'. No real person's likeness, brand or cloned voice.,,,` (put quotation marks round the sentence in a CSV file, because it contains commas).

## 6. Hand-off

Name each clip by its episode and shot: `ep01-shot-01.mp4`. In LahLah Drama open Film the shots, step 3, Choose clips, and set Made with to ChatGPT. Working without LahLah Drama? Write `lahlah-edit.json` (schema in `references/lahlah-edit-schema.md`).

## Stops

- No shot before the storyboard is approved.
- Show the list of shots and moves and wait for a yes. Stop if a usage limit is reached.
- Never reword a refused prompt to get the same content past the check.

## Checks

```bash
python3 scripts/prompt_log_check.py outputs/prompt-log.csv   # must print RESULT: PROMPT LOG OK
```
By hand: the same face, hair, shirt and watch in every shot. The prop in the right state in every shot. One action per shot. No readable text. No real person or brand.
