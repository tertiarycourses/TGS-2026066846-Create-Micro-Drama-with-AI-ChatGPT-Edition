---
name: micro-drama-edit
description: Edits clips and voice files into a finished 1080x1920 vertical episode, by hand in LahLah Video or CapCut or with code in ChatGPT, with the cinematic finish and the course edit decision list. Use for "edit episode 1", "rough cut", "add captions".
---

# Micro drama edit

Separate clips become one episode when the cuts, the sound and the look agree. Choose a route, then apply the same finishing recipe.

## Choose the route

- A. LahLah Video (the course route). You edit. LahLah Drama sends the clips, captions and end card to the timeline in one press. Task 3 asks for a screenshot of YOUR editing timeline with the episode in the preview: use A or B.

- B. CapCut by hand. You edit. A good second choice if you know CapCut or cannot install LahLah Video.

- C. All in ChatGPT. ChatGPT cuts a fast rough cut with code from your edit decision list. Finish and screenshot it in A or B for the exam.

## The cinematic finishing recipe

Details, timings and settings are in `references/cinematic-finishing.md`.

1. **Hook first.** The first image is the loudest moment and it is over by second 3. Never open on a logo or a recap.
2. **Cut on action.** Leave a movement half-finished in one shot and finish it in the next. Trim every shot to its beat. No shot over 10 s, average under 8 s.
3. **Match the joins.** Same colour adjustment on every shot from the same place. Flip a shot to fix an eyeline. Cover a bad join with a sound that starts before the cut.
4. **Name card** the first time each character appears ("MEI LIN · the granddaughter"), small, upper third, 2 s.
5. **Flashback** = a dreamy look (lower contrast, a little glow, warmer or desaturated) with a white flash going in and a white flash coming out, so it is clear we went back in time.
6. **Captions** for every line, because many people watch with the sound off: two lines at most, large, high contrast, above the app buttons. Keep the top 10% and the bottom 20% of the frame clear, and the lower right (like, comment, share). Correct every name and Singlish word by hand.
7. **Sound**: dialogue first (peaks near -6 dB), room tone under everything so silence never drops to nothing, a sound effect on each action, music last and 12 to 18 dB below the dialogue.
8. **The cliffhanger ending**: freeze the last frame on the reaction face, pull the colour out (black and white), hold 1.5 to 2 s, then the end card typed in the editor: "EP 2 · TOMORROW 8PM".
9. **Export** 1080x1920, 30 fps, MP4 (H.264, AAC). Watch it on a phone held upright before anyone else sees it.

## Route A: LahLah Video

1. Open LahLah Video and switch on Settings, API, Allow API control (once). In LahLah Drama press Export, add your clips in step 3, then press **Open episode 1 in LahLah Video**. Every shot lands on the timeline in order, with the captions from the script and the end card.
2. No LahLah Drama? `chatgpt-shots` writes `lahlah-edit.json` (schema `lahlah-edit/1`) next to the clips. In LahLah Video use File > Open edit... and choose it.
3. You make the cuts. Drag a clip's edge to trim, press S to split, right-click a clip for a freeze frame, and give the last shot the Noir look. The command bar also takes plain words ("split here", "add text 'MEI LIN' at 3 seconds").
4. Check the frame at the hook (t = 1), each name card and the last frame. Export, Download MP4, 1080p, 30 fps. Screenshot the timeline with the episode in the preview (Practical Exam Task 3).
5. Prefer CapCut? LahLah Video has a button that hands the trimmed clips and a captions file to CapCut.

## Route B: CapCut by hand

1. New project, ratio 9:16. Import `clips/`, `audio/` and the stills. Drop shots in shot-list order.
2. Trim to the beat sheet. Cut on action. Log every cut in `edit-decision-list.csv` as you go.
3. Adjust: copy one colour adjustment onto every shot from the same location.
4. Text: a name card for each first appearance. Auto captions, then correct by hand. Place them above the bottom 20%.
5. Flashback: Effects > a soft glow or dream filter on the flashback clips, and a white flash transition in and out.
6. Last shot: freeze frame on the face, Adjust > Saturation all the way down, 2 s, then the typed end card.
7. Audio: voices, room tone, SFX, music under the voices.
8. Export 1080p, 30 fps, MP4. Screenshot the timeline with the episode in the preview (Practical Exam Task 3).

## Route C: entirely in ChatGPT

ChatGPT writes and runs code, so it can cut, caption and export a rough cut from one message. Tested on 24 Dec 2026 with GPT-6.3 Astra in Codex: three shots, two captions, a lid scrape, a freeze and an end card, 11.5 seconds at 1080x1920. It looked at the frames and measured the sound. It said that it could not judge the mix by ear, so you still watch and listen to every cut.

1. **Give it the edit decision list**, not a vague request: which clip, how many seconds, when each sound starts, the caption text and position, and the ending. Example (Lab 5):

```text
ROUGH CUT. With code, cut rough-cut.mp4: 1080x1920, 24 fps, H.264, AAC stereo, from this edit decision list:
1. ep01-shot-01.mp4, first 3.0 seconds. lid-scrape.wav starts at 0.2 s.
2. ep01-shot-04.mp4, first 3.5 seconds. Caption: Thirty days, Mei Lin.
3. ep01-shot-06.mp4, first 3.5 seconds. Caption: I can fix this.
4. End card, 1.5 seconds: the last frame of shot 6 held still in black and white, with the words: Episode 2, tomorrow 8 pm
room-tone.wav runs under everything. Captions: white, bold, thin dark outline, two lines at most, centred, between 62% and 72% of the frame height.
Check the file. Tell me what matches, what does not, and what you cannot judge.
```

2. **Check what comes back.** Watch it on a phone. In the course test the cut was exact and the story was not: the empty slot in the tin sat in the middle in Shot 1 and at the far right in Shot 6. One caption also sat on a sheet of white paper and was hard to read.
3. **Fix in plain words, one change at a time**: "Move the caption in shot 4 up to 55% of the frame height."
4. Exact commands for the freeze-frame ending, white flashes, name cards, captions and music under the voices are in `references/ffmpeg-recipes.md`. `scripts/burn_text.py` burns in text when ffmpeg has no text filter.

For the Practical Exam, open the clips in LahLah Video or CapCut and screenshot that timeline (Task 3 asks for YOUR editing timeline).

## The edit decision list (course format)

`edit-decision-list.csv`, columns exactly:
```
shot,in_sec,out_sec,length_sec,reason_for_the_cut,continuity_fix
1,0,3,3,cut the moment the gap is seen: the question is asked,
4,20,27,7,cut on his hand reaching out: the paper finishes the move in shot 5,flipped shot 4 so Darren looks screen-left towards Mei Lin
8,53,60,7,freeze on her eyes; colour pulled out; end card typed,
META:captions_in_safe_zone,,,,yes,
META:dialogue_peak_db,,,,-6,
META:music_below_dialogue_db,,,,15,
META:export,,,,1080x1920 30fps mp4,
```
Every cut has a reason. At least one continuity fix is logged. Total 55 to 65 s. Hook 3 s or less.

## Stops

A new picture uses part of the ChatGPT plan's limit: fix in the edit first (trim, flip, re-time, cover with sound) and regenerate only when the shot itself is wrong. Renders in LahLah Video cost nothing.

## Checks

```bash
python3 scripts/edit_check.py outputs/edit-decision-list.csv   # must print RESULT: EDIT OK
ffprobe -v error -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of compact outputs/kueh-heiress-ep1.mp4
```
The file must be 1080x1920, about 30 fps and 55 to 65 s. Then: captions readable and inside the safe zone. No line drowned by music. The last frame is the frozen face.
