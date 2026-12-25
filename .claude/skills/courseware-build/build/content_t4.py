"""Topic 4 · Generating Assets with AI (LO4). Same spec format as content_t1.py."""
import mock_data as M
from data_labs import LABS

APP25 = "LahLah Drama, a free course app by Tertiary Infotech Academy. Sample series The Last Cup, drawn with AI; every person is fictional. Screen captured 25 Dec 2026."
_L4 = LABS[3]
_SHOT1 = next(st["prompt"] for st in _L4["steps"] if st["title"].startswith("Generate Shot 1"))
_SRC_HF = "Course test with GPT-6.3 Astra in Codex (ChatGPT plan, no credits), 24 Dec 2026. Tools change often; check the app on the day."

A = [
 dict(k="statement", big="Yesterday you planned.\nToday every row of the shot list becomes a file.", t="Yesterday you planned. Today every row of the shot list becomes a file.",
      small="Day 1 recap: a Format Sheet, a series bible, a 47-word script and eight shots with coverage decisions. Four of those shots are generated today, "
            "with one character sheet, one backplate and three voices.",
      x="Day 1 produced the plan: the format rules, the series bible, the Episode 1 script and a shot list with a coverage decision for every shot. "
        "Today each planned shot becomes a generated asset, each asset is judged against the script, and the assets are edited into an episode."),
 dict(k="table", t="A Video Prompt Has Five Parts. Write All Five, Every Time.", s="A vague prompt lets the model choose. Five named parts make the choices yours.",
      head=["Part", "It answers", "Shot 1 of The Kueh Heiress"],
      body=[("SHOT TYPE", "How close, what angle, does the camera move?", "Extreme close-up, static camera, vertical 9:16"),
            ("SUBJECT", "Who or what, with the details that identify them", "A woman's hands with a thin silver watch; a dented vintage biscuit tin"),
            ("ACTION", "ONE thing that happens", "The lid lifts to show the recipe cards with one empty gap"),
            ("LIGHTING", "Where the light comes from and its colour", "One warm tungsten bulb from above, deep teal shadows"),
            ("STYLE", "The look, lens and mood", "Photorealistic drama, shallow depth of field, 35mm film grain, slow and tense")],
      colw=[1.8, 4.4, 5.9],
      tip="Add two more lines when they help: AUDIO (what we hear) and AVOID (readable text, extra people, camera shake).",
      x="A video prompt has five parts: shot type, subject, action, lighting and style. Write all five as labelled lines. Shot type covers framing, angle and camera movement. "
        "Subject names who or what, with identifying details. Action is one thing that happens. Lighting gives the source and colour. Style sets the look. "
        "Two optional lines help: audio, and a list of what to avoid."),
 dict(k="compare", t="Same Shot, Two Prompts", s="Both ask for the opening shot. Only one tells the model what the script needs.",
      left=("Vague", "question", ["'A woman opens an old tin of recipes in a shop, cinematic.'", "The model picks the framing: usually a wide shot", "The model picks the light: usually daylight",
                                  "She may smile; the tin may be new; a second person may appear"]),
      right=("Five-part", "check", ["Extreme close-up: we see only hands and tin", "The watch identifies her without a face", "One action: the lid lifts, the gap shows",
                                    "One bulb, teal shadows: the mood of the whole series"]),
      tip="A good prompt reads like a row of your shot list, because it is one.",
      x="Compare two prompts for the same shot. The vague prompt leaves framing, light, expression and even the number of people to the model. The five-part prompt fixes each of them, "
        "and it reads like a row of the shot list. That is the point of planning: the shot list is the prompt, written early."),
 dict(k="flow", t="One Face Across Every Shot: the Character Sheet Method", s="Most AI micro dramas break here. Five habits hold a character together.",
      steps=[("user", "Generate one sheet", "Front without the head, back and a face close-up, one outfit, plain grey."),
             ("image", "Attach it every time", "Use it as the reference picture for every shot of that character."),
             ("hash", "Repeat four identity words", "Low ponytail, blue shirt, rolled sleeves, silver watch. Never reword them."),
             ("cube", "Lock the place too", "One backplate of the shop, reused, so the room does not change."),
             ("eyecheck", "Compare side by side", "Put each new shot beside the sheet before you accept it.")],
      tip="In the course test, Shot 6 with the three sheets attached kept her face, shirt, watch and the tin. Shot 1 without them drew a different tin.",
      src=_SRC_HF,
      x="Character consistency is where most AI micro dramas break. Generate one character sheet with three panels: the body from the front with the head left out, the body from the back and a close-up of the face. Attach that image to every shot of the character. "
        "Repeat the same identity words in every prompt and never reword them. Generate one backplate of the location and reuse it. Then compare each new shot with the sheet before accepting it."),
 dict(k="cards", t="Images First: Sheets, Backplates and Stills", s="Stills are quick to generate and quick to fix. Get them right before you spend on video.", cols=3,
      items=[("Character sheet", "Front without the head, back, face close-up, even light, no text. It is a reference, not a poster.", "user"),
             ("Backplate", "The empty location at the right time of day. No people, no readable signs, static camera height.", "image"),
             ("Story stills", "A photograph, a prop, a detail. Animate them in the editor with a slow push-in under voice-over.", "camera")],
      tip="Approve the still first, then ask code to move it: the clip can only be as good as the picture it starts from.",
      x="Generate images before video. A character sheet is a plain reference with three views. A backplate is the empty location with no people or readable signs. "
        "Story stills, such as an old photograph, can be animated in the editor with a slow push-in. The code moves the still you approved, so judge the picture before you ask for the clip."),
]

DISCUSS = dict(k="table", t="Where Does AI Video Break the Illusion?", s="Rank these four flaws from 'viewers forgive it' to 'viewers leave'. Defend your top and bottom choice.",
      head=["Flaw", "What the viewer sees", "Forgive or leave?"],
      body=[("The face drifts", "Mei Lin's jaw and hair change between shot 2 and shot 6", ""),
            ("Garbled text", "The sale notice shows letters that are not words", ""),
            ("Odd hands", "A sixth finger for half a second as the tin opens", ""),
            ("Flat voice", "Ah Ma's voice note sounds read, not felt", "")],
      colw=[2.2, 6.5, 3.4],
      tip="Then decide: which flaw would you fix by regenerating, which by re-planning the shot, and which in the edit?",
      x="Discussion. Rank four common flaws by how much a viewer will forgive: a drifting face, garbled text, odd hands and a flat voice. Then decide how you would fix each: regenerate, re-plan the shot or solve it in the edit.")

DEMO1 = [
 dict(k="prompt", t="Shot 1, Version 1: the Prompt the Trainer Starts With", s="Watch the first result. It will be wrong in at least one way, and that is the lesson.",
      text=_SHOT1, side=[("wand", "Tool", "ChatGPT with GPT-6.3 Astra. It draws a still first: judge that before you ask for any movement."), ("eyecheck", "Judge against", "Shot list row 1: ECU, hands and tin, one gap visible, 3 seconds."),
                         ("edit", "Then", "Log the mismatch. Change ONE line. Generate again.")], label="PROMPT  ·  Shot 1, version 1  ·  five parts plus AVOID",
      x="Demonstration. The trainer generates Shot 1 from a five-part prompt and judges the result against row 1 of the shot list. The first result usually hides the gap in the cards, "
        "so the trainer logs the mismatch and changes one line of the prompt."),
 dict(k="table", t="Three Versions of Shot 1, From the Course Test", s="The log is what you are assessed on. It shows that you refined on purpose, not by luck.",
      head=["Version", "Result against the script", "The change", "Accepted"],
      body=[("1", "A different tin, brown knitted sleeves, handwriting on the cards", "none: first attempt, nothing attached", "no"),
            ("2", "The right tin. Still brown sleeves, faint handwriting, cards in two stacks", "REFERENCES: the tin sheet attached", "no"),
            ("3", "Blue rolled sleeves, watch on the left wrist, one clear gap. The cards look thick", "SUBJECT: her sleeves, hands and watch described", "yes")],
      colw=[1.1, 5.4, 4.4, 1.2],
      tip="Each version changed one line, so we know what each change did. Two changes at once would hide the answer.",
      x="Demonstration, continued, with the real Prompt Log from the course test on 24 December 2026. Version 1 had no references and drew a different tin, brown knitted sleeves and handwriting on the cards. "
        "Version 2 changed one thing, attaching the tin sheet: the tin came right, but the sleeves were still brown because the prompt never described them. Version 3 changed the subject line to name "
        "her rolled blue sleeves and the watch on her left wrist, and both came right. The cards still look like thick blocks and carry faint marks. It was accepted because the shot is on screen for three seconds."),
 dict(k="shot", t="Shot 1, Three Versions Side by Side", path="gpt-shot1-versions.png",
      s="Look for the one thing that changed each time, and for what the prompt never mentioned.",
      steps=[("Version 1", "The model invents a tin. It is a good picture of the wrong prop."),
             ("Version 2", "The tin sheet fixes the tin. Nobody asked for blue sleeves, so they stay brown."),
             ("Version 3", "The subject line describes her sleeves and watch. Now these are Mei Lin's hands."),
             ("Still not perfect", "The cards are thick, with faint marks. Good enough for three seconds?")],
      label="Course test with GPT-6.3 Astra in Codex, 24 Dec 2026 · Shot 1, versions 1 to 3",
      x="Demonstration, continued. Put the three versions next to each other. Version 1 is a handsome picture of the wrong tin. Version 2 had the tin sheet attached, so the tin is right, and the sleeves are still brown because the prompt did not describe them. "
        "Version 3 described the sleeves, the hands and the watch. Ask learners whether they would accept it: the cards look thick and have faint marks, and the shot lasts three seconds."),
]

B = [
 dict(k="cards", t="Voice, Dialogue and Sound: Record the Lines, Make the Sounds", s="Viewers forgive a soft picture sooner than a wrong voice.", cols=4,
      items=[("Voice-over", "The lead's thoughts over a still or an insert. No lip-sync needed, so it is the safest way to deliver lines.", "chat"),
             ("Dialogue", "Short lines, one voice per character, kept the same all series. Put long lines over a reaction shot.", "users"),
             ("Sound effects", "Lid scrape, shutter rattle, phone buzz. Three well-placed effects make a generated room feel real.", "bolt"),
             ("Music and room tone", "A quiet bed under everything; music only where the story turns.", "megaphone")],
      tip="Direct a voice like an actor: age, mood and pace. In this edition your class is the cast. Give one note, then record the next take.",
      src=_SRC_HF,
      x="Sound makes generated pictures believable. Voice-over is the safest way to deliver lines because it needs no lip-sync. Keep dialogue short and give each character one voice for the whole series. "
        "Add a few sound effects on actions, a quiet room tone under everything, and music only where the story turns. Direct each voice with a note on age, mood and pace. In this edition ChatGPT writes the direction and you or a classmate record the line in LahLah Video, so the accent is real."),
 dict(k="loop", t="Refine Until It Matches the Script, Then Stop", s="Refinement is a loop with an exit. Three versions, then a decision.",
      steps=[("wand", "Generate", "Run the five-part prompt once."), ("eyecheck", "Judge", "Compare with the shot list row: framing, subject, action, light, length."),
             ("pen", "Change one line", "The part that caused the mismatch, and only that part."), ("clipboard", "Log it", "Version, result, change, accepted or not."),
             ("flag", "Decide", "After three versions: accept, re-plan the shot, or build it in the editor.")],
      tip="A shot that fails three times is usually a planning problem. Go back to the shot list, not to the prompt.",
      x="Refining a prompt is a loop: generate, judge against the shot list, change one line, log it. The loop needs an exit. After three versions, decide: accept the best one, "
        "re-plan the shot so the tool can make it, or build it in the editor. A shot that fails three times is usually asking for something the tool cannot do."),
 dict(k="table", t="Rights, Likeness and Disclosure: Decide Before You Generate", s="Three questions for every asset. The platform rules are quoted from their help pages.",
      head=["Question", "The rule", "In this course"],
      body=[("Whose face and voice?", "Do not generate a real person's likeness or clone a real voice without written consent.", "All characters are fictional; voices are recorded by the class with consent, never cloned"),
            ("Whose marks?", "No real brands, logos, shop signs or copyrighted characters.", "Ondeh Days and KuehLab are invented"),
            ("Must I label it? TikTok", "Creators must label AI-generated content that contains realistic images, audio or video.", "AI-generated label on"),
            ("Must I label it? YouTube", "Disclose AI-generated or altered content that seems realistic, for example a realistic scene that did not occur.", "Altered-content box ticked"),
            ("May I use it commercially?", "It depends on the tool's terms and your plan. Read them before client work.", "Check with your trainer and the tool's terms")],
      colw=[2.6, 5.8, 3.7],
      src="TikTok Support: AI-generated content · YouTube Help: Disclosing use of GenAI content (both checked 20 Nov 2026). This slide is not legal advice.",
      x="Ask three questions before generating any asset. Whose face and voice is this? Never use a real person's likeness or voice without written consent. Whose marks are these? "
        "Use no real brands or logos. Must I label it? TikTok requires a label on realistic AI-generated content, and YouTube requires disclosure of realistic altered or synthetic content. "
        "Finally, check the tool's terms for commercial use before working for a client."),
]

DEMO2 = [
 dict(k="prompt", t="One Voice Line, One Room Tone and the Disclosure Row", s="Your trainer directs Ah Ma's voice note and records it, then fills in the last row of the Prompt Log.",
      text="[Ah Ma, voice note. Elderly woman, warm, slightly breathless, slow.]\n"
           "Mei Mei, if you are hearing this, the tin is yours now. One thing. Don't trust Vivian...\n\n"
           "ROOM TONE, made with code: quiet shop interior at night, faint refrigerator hum, distant traffic, 30-second WAV, no music.\n\n"
           "DISCLOSURE ROW: All images, clips and sound effects in Episode 1 are AI-generated; the voices are recorded by the class, with consent. AI label ON for TikTok, Reels and Shorts; "
           "caption states 'AI-generated fiction'. No real person, brand or cloned voice.",
      side=[("chat", "Direct the voice", "Age, mood and pace before the line. Then press R in LahLah Video and read it aloud."), ("megaphone", "Room tone", "One bed for the whole episode."),
            ("shield", "Disclosure", "Written now, used when you publish in Lab 6.")], label="VOICE  ·  SOUND  ·  DISCLOSURE",
      x="Demonstration. The trainer reads the direction for Ah Ma's voice note, records the line in LahLah Video with the R key, gives one note and records it again. ChatGPT then makes a room tone for the shop with code. The trainer fills in the disclosure row of the Prompt Log: "
        "what is AI-generated, whose voices were recorded and which labels will be switched on at publishing. ChatGPT cannot hear its own sounds, so play the room tone before you use it."),
]

DEBRIEF = dict(k="cards", t="Lab 4 Debrief: Your Worst First Result", s="Show the class one failed first attempt and the single change that fixed it.", cols=3, dark=True,
      items=[("What went wrong?", "Show version 1 beside the shot list row. Name the mismatch in five words.", "alert"),
             ("What did you change?", "Read out the one line you rewrote.", "pen"),
             ("What would you re-plan?", "Name one shot you would rewrite in the shot list rather than prompt again.", "route")],
      x="Discussion. Each volunteer shows a failed first result, the one line they changed and its effect, and names one shot they would re-plan instead of prompting again.")

# ====================================================================== v2.0 additions (28 Nov 2026): sheets, cinematic prompts; ChatGPT Edition 1.0: the ChatGPT workflow
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("Mei Lin's Face Changes Between Shot 2 and Shot 3. What Do Viewers Do?",
        ["Nothing. Nobody notices", "They notice, but keep watching", "They stop believing and swipe", "They comment 'AI' and keep watching"],
        "Faces changing between scenes is one of the biggest problems in AI micro drama. Today's first fix is the character sheet.")

_after(A, "One Face Across Every Shot: the Character Sheet Method",
 dict(k="charsheet", t="The Character Sheet: Front Without the Head, Back, Face Close-Up", path="dr-characters.jpg",
      s="One image per character, on plain grey. ChatGPT takes the outfit from the body and the face from one place only.",
      notes_=[("Leave the head off the front", "If two panels show a face, the model may use one in one shot and the other in the next. One face reference, one face."),
              ("Back view, same outfit", "Shots from behind and over the shoulder stay true to the clothes, the hair and the bun or ponytail."),
              ("Face close-up on the right", "Made first as its own picture. In your lab: MeiLinFace first, then the outfit, and the two become MeiLinSheet.")],
      label="LahLah Drama · Character Sets, The Last Cup", src=APP25,
      tip="Plain grey background, not white or black. The three look words under each name go into every prompt. A flashback look is a second sheet: change the clothes, keep the face.",
      x="The screen shows two finished sheets in LahLah Drama: Rachel Seah and Marcus Thio, two characters of the sample series The Last Cup. Both were drawn with AI and both people are fictional. "
        "A character sheet is one image with three panels on a plain grey background: the full body from the front with the head left out, the full body from the back, and "
        "a close-up of the face. The front panel has no head on purpose: if the sheet showed two faces, ChatGPT might copy one in one shot and the other in the next. "
        "Make the face first as its own picture, then combine it with the outfit. The three look words under each name, such as sleek high bun, emerald green blazer and gold hoop earrings, go into every prompt. "
        "For a second look, such as a flashback outfit or hair let down, edit the approved sheet and keep the face the same."),
 dict(k="shot", t="Props and Places Get Sheets Too", path="dr-locations.jpg", s="If it shows up twice, it gets a sheet. Every sheet gets a name you reuse.",
      steps=[("Places: empty, with their light", "No people; they come from their own sheets. Write the light under each place."),
             ("Three-quarter view if you can", "The lobby shows more of its room than the straight-on boardroom, so the model guesses less."),
             ("Props: every angle, every state", "TinSheet: closed, open, the gap in the cards, the torn half card. The silver watch gets a close-up."),
             ("One name, one order, one log", "Attach the person, then the place, then the prop. Log each sheet with its prompt.")],
      label="LahLah Drama · Locations, The Last Cup", src=APP25,
      x="The screen shows the four places of The Last Cup in LahLah Drama: the office lobby, the boardroom, the coffee stall and the office pantry. Each one is empty and has its light written under it, so every shot in that room is lit the same way. "
        "Anything that appears in more than one shot gets its own reference picture. Locations are generated empty, because the people come from their own sheets. A three-quarter view shows more of the layout than a straight-on view, "
        "so the model guesses less when the camera angle changes. In your series, ShopNight is the counter, the mosaic floor and one bulb. A prop sheet shows the object from every angle and in every state it appears in, such as "
        "the tin closed, open and with the missing card. Small details, such as Mei Lin's silver watch or Vivian's jade bangle, get a separate close-up. Give each reference one name: MeiLinFace, MeiLinSheet, TinSheet, ShopNight. Name it when you attach it; in the prompt, say what it shows. "
        "Attach them in the same order every time: the person, then the place, then the prop, as LahLah Drama numbers them. Each sheet is a row in the Prompt Log, with its prompt and the version you accepted."))

_after(B, "Voice, Dialogue and Sound: Record the Lines, Make the Sounds",
 dict(k="table", t="Cinematic Prompting: Beyond the Five Parts", s="Keep the five-part prompt. Add these lines when the shot has people, a prop, speech or a move.",
      head=["Add", "What it does", "Example for Episode 1"],
      body=[("REFERENCES", "Numbers the attached sheets, by content", "Image 1 is the woman, Image 2 the shop, Image 3 the tin"),
            ("CAST", "Names everyone, then closes the door", "Mei Lin, and nobody else"),
            ("PROP STATE", "Says which view of the sheet to copy", "The tin in the state shown in view 3 of Image 3"),
            ("MOVE", "What the code does to the still", "Push in from 100% to 112% towards her face, faint bulb flicker, light grain"),
            ("VOICE FILE", "Each line recorded apart, laid in during the edit", "'I can fix this.' Quick, flat, holding back tears. Two takes"),
            ("FILM LOOK", "The same line in every prompt of the series", "Warm tungsten key, teal shadows, 35mm grain, shallow depth of field")],
      colw=[2.0, 4.0, 6.1],
      src=_SRC_HF,
      tip="The code moves the camera and the light, never the person. Choose looks, pauses and hands at rest, and let the voice carry the acting.",
      x="The five-part prompt (shot type, subject, action, lighting, style) stays the core of every video prompt. For cinematic shots with people and speech, add six lines: "
        "the references in the order they are attached, the cast closed with 'and nobody else', the state of the prop, the move the code will make, "
        "the spoken line recorded separately and laid in during the edit, and one film look repeated in every prompt of the series so every shot looks like the same show. "
        "In the course test only the camera, the light and the dust moved. Nobody blinked. Choose shots where stillness suits the scene."),
 dict(k="shot", t="ChatGPT Draws the Shot, Then Moves It with Code", path="gpt-sheets-to-shot.png",
      s="Three sheets, then a shot that kept the face, the shirt, the watch and the tin. From the course test.",
      steps=[("One chat per show", "Name it Kueh Heiress. Give every picture a file name, so you can ask for it later."),
             ("Ask for its own check", "'Tell me what is wrong with each picture.' It reported the thick cards."),
             ("Attach every sheet", "Shot 6 had all three and matched. Shot 1 had none and drew a different tin."),
             ("Then ask for the move", "Code pushes in and flickers the bulb. Her face and hands stay still.")],
      label="Course test with GPT-6.3 Astra in Codex, 24 Dec 2026 · MeiLinSheet, ShopNight and TinSheet, then Shot 6",
      x="ChatGPT runs the whole asset stage in one chat. In the course test it made the character sheet, the tin sheet, the empty shop and the first Shot 1 in about three minutes, and it reported its own faults when asked, such as recipe cards that look like thick blocks. "
        "Shot 6, drawn with all three sheets attached, kept Mei Lin's face, shirt and watch, and the tin. Code then turned the still into a five-second clip at 1080 by 1920. Be honest with learners about the limit: the camera, the light and the dust move, and the person does not. "
        "For moving people, connect a video app such as Higgsfield to ChatGPT; it needs a paid plan and credits of its own."),
 dict(k="flow", t="The ChatGPT Workflow Has Two Stops", s="ChatGPT does the heavy work. You decide at the two points where your time and usage limit are at risk.",
      steps=[("file", "Plan", "The showrunner skill reads the brief, the bible and the show notes, and writes the episode plan."),
             ("user", "Sheets", "Characters, props and places, each one checked and given a file name."),
             ("eyecheck", "STOP 1: storyboard", "One sketch per shot. You check every face against the sheets."),
             ("list", "STOP 2: clip list", "ChatGPT lists every shot, its move and its line. Nothing is made until you say yes."),
             ("video", "Stills, moves, cut", "One still per shot, moved with code, then a rough cut from your list.")],
      tip="Finish the first scene before the rest: it sets the look, and a wrong tin there repeats in every scene after it.",
      x="With the course skills, ChatGPT can run the whole pipeline in one conversation. Two stops keep you in charge: the storyboard review, where every face is checked "
        "against the sheets while a fix takes seconds, and the clip list, where ChatGPT shows every shot, move and line and waits for your approval. ChatGPT plans have usage limits that OpenAI can change, "
        "so finish the first scene as a test and fix the plan before you make the rest."))

_after(DEMO2, "One Voice Line, One Room Tone and the Disclosure Row",
 dict(k="shot", t="Say Which State of the Prop You Want", path="gpt-tin-state.png",
      s="Shot 6, twice. Both have all three sheets attached. Only one shows the missing card.",
      steps=[("What went right", "Her face, shirt, watch and the tin match the sheets in both."),
             ("What went wrong", "'The open tin from Image 3.' The sheet shows three open states, and the model picked the empty one."),
             ("The one change", "'In the state shown in view 3 of Image 3: five blank cream cards, one empty slot.'"),
             ("Still to fix", "The empty slot moved to the far right. In view 3 it sits before the last card.")],
      label="Course test with GPT-6.3 Astra in Codex, 24 Dec 2026 · Shot 6, versions 1 and 2",
      x="A real failure from the course test. Shot 6 version 1 had the shop, the character sheet and the tin sheet attached, and everything matched except the one thing the story needs: the tin was empty. The prompt said 'the open tin', "
        "and the prop sheet shows the open tin in three states, so the model chose one. Version 2 changed only the action line and named the state: view 3, five blank cards and one empty slot. The cards came back. "
        "The slot is now at the far right, while the sheet has it before the last card. A prop sheet with many states needs a prompt that says which one."))

QUIZ = [
 ("Why does the front panel of a character sheet have no head?",
  ["To save usage", "So the model has only one face to copy: the close-up", "Because heads are hard to generate", "To leave room for the name"], 1,
  "Two faces on one sheet let the model pick a different one in different shots. One face reference keeps the character the same."),
 ("The tin appears in four shots: closed, open, with a gap, and with a torn card. What do you make?",
  ["Nothing: describe it in each prompt", "One prop sheet that shows every angle and every state", "Four separate videos", "A location sheet"], 1,
  "If it shows up twice, it gets a sheet, with every state it is seen in."),
 ("When may ChatGPT make the clips?",
  ["As soon as the script is written", "After you have checked the storyboard and approved the clip list", "Whenever usage is left on your plan", "Only at 1080p"], 1,
  "Two stops: check the storyboard while a fix takes seconds, then approve the clip list. No clip is made before both."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('What Broke First When You Generated Your Shots?', ['The face changed between shots', 'The prop changed state', 'The voice did not fit the character', 'A stranger walked into the frame'])

# ====================================================================== v3.0 (24 Dec 2026): genres, good practice, app demonstrations, prompt demos
import content_v3
content_v3.extend(4, globals())
