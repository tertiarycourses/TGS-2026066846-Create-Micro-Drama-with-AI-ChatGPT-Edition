---
name: chatgpt-voice-direction
description: Writes a short direction for every spoken line of a micro drama episode so that people who are not actors can record it in LahLah Video, and makes room tone and sound effects with code. Use for "direct my lines", "how should she say this", "make a room tone".
---

# ChatGPT voice direction

In this edition people record the voices. ChatGPT writes the direction, and you or a classmate reads the line in LahLah Video. The accent is real, and nobody's voice is cloned.

## Cast the voices once

- Read the voice cards in `show-notes.md`. Each card gives age, pace, warmth and how the character sounds when hurt.
- Give each character one person for the whole series, and write the name of the reader in `show-notes.md`.
- Ask before you record anyone. Say what the recording is for and where it will be shown. Keep a written yes if the episode will be published.

## Direct the lines

For each line give five things: the feeling in three words, the pace, where to pause, which word to lean on, and one mistake to avoid. Keep the script's words exactly.

```text
Direct these lines for people who are not actors. For each one give: the feeling in three words, the pace, where to pause, which word to lean on, and one mistake to avoid. Keep the words exactly as written.
Mei Lin (27, quick, flat, holding back tears): "I can fix this."
Ah Ma, voice note (elderly woman, warm, slightly breathless, slow): "Mei Mei, if you are hearing this, the tin is yours now. One thing. Don't trust Vivian..."
Darren (30, polite, uncomfortable, quick): "Thirty days, Mei Lin. After that, the shop is sold."
```

## Record

1. In LahLah Video put the playhead where the line starts and press R to record on the Voice-over track.
2. Read it twice: once as directed, once slower. Give one note between takes, never three.
3. Keep the better take. Trim the silence at both ends. Log the line in `prompt-log.csv` with the tool `Recorded in LahLah Video`, the direction as the prompt and `yes` on the take you kept.

## Room tone and effects

Ask for sounds made with code, with the length and the content: "room-tone.wav, 30 seconds, quiet shop at night, faint refrigerator hum, distant traffic, no music" and "lid-scrape.wav, 1 second, a metal tin lid scraping open". In the course test ChatGPT made both, measured them and said that it could not listen to them. Play each sound before you use it. A real lid recorded with your phone may be better.

## Rules

- Never clone or imitate a real person's voice.
- The disclosure row says what is AI-generated and that the voices are recorded with consent.
- Keep one voice per character across the whole series.
