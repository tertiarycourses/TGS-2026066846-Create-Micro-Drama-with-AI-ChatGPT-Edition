"""What differs in this edition's version 3 slides and labs: the video tool. ChatGPT Edition (GPT-6.3 Astra)."""
import mock_data as M  # noqa: F401  (keeps the import order of the content modules)

_MOVE = "MOVE: then use code to turn the picture into a 5-second MP4, 1080x1920, 24 fps, silent. Push in from 100% to 110% towards her face, faint light flicker."
DEMO_PROMPT = ("Attach the two pictures first: the character sheet, then the empty lobby. Draw one picture.\n"
 "REFERENCES: Image 1 is the woman, Image 2 is the lobby.\n"
 "SHOT TYPE: medium close-up, slow push-in, vertical 9:16, face in the upper third.\n"
 "SUBJECT: the same woman as Image 1: sleek high bun, emerald green blazer, gold hoop earrings. Her left sleeve is stained with coffee.\n"
 "ACTION: she pulls the stained sleeve away and looks down at someone below the frame.\n"
 "LIGHTING: soft morning daylight from tall windows on the left, warm ceiling glow.\n"
 "STYLE: photorealistic drama, natural skin, shallow depth of field, muted warm colours, restrained acting.\n"
 "CAST: Rachel, and nobody else.\n"
 "AVOID: readable text, logos, distorted hands, looking into the lens.\n" + _MOVE)
_SRC = "Course test with GPT-6.3 Astra in Codex (ChatGPT plan, no credits), 24 Dec 2026. All people are AI-generated."

TOOL = dict(
 id="chatgpt", name="ChatGPT", made_with="ChatGPT", writer="ChatGPT", clip_note="a still, moved with code",
 demo_prompt=DEMO_PROMPT,
 tools_short={3: "ChatGPT · LahLah Drama · a spreadsheet", 4: "LahLah Drama for the prompts · ChatGPT for pictures, moves and sounds · a spreadsheet", 6: "ChatGPT · LahLah Video · a spreadsheet"},
 admin_film="ChatGPT draws the sheets and shots, moves them with code and makes the sounds.",
 admin_sub="Use a ChatGPT plan that includes GPT-6.3 Astra: Plus, Pro, Business, Enterprise or Edu (OpenAI, checked 24 Dec 2026).",
 admin_notes="Check before Day 1 that every learner can sign in to ChatGPT and choose GPT-6.3 Astra. OpenAI lists it for Plus, Pro, Business, Enterprise and Edu plans. Pair a learner who has no such plan with a neighbour for Lab 4, or give them the trainer's test assets in labs/trainer-reference/chatgpt-test/. "
   "Say this early: ChatGPT has no video camera of its own. It draws a still and moves it with code, so the camera and the light move while people stay still. The course test on 24 Dec 2026 ran in Codex with a ChatGPT plan: ten pictures, four clips, two sounds, a rough cut and a cover in about ten and a half minutes, with no credits.",
 account_t="ChatGPT account", account_d="chatgpt.com or the app, on a plan that includes GPT-6.3 Astra. Sign in, choose the model and send one message today.",
 demo_before="Attach both pictures. Judge the still before you ask for the move.",
 demo_x="In ChatGPT, attach the character sheet and the empty lobby, paste the prompt and ask for one picture. When the still matches the row, ChatGPT moves it with code. Her line is recorded separately and laid in during the edit, because a moved still cannot speak.",
 film=dict(t="Save One ZIP, Then Film in ChatGPT", path="dr-film-chatgpt.png",
   s="Story, scripts, prompts and pictures leave LahLah Drama in one file.",
   steps=[("Press Export, step 2, ChatGPT", "The step is called Film the shots."),
          ("Save the ZIP, copy the message", "Attach the ZIP to a new chat with GPT-6.3 Astra. Paste the message."),
          ("No video app? Ask for stills", "'Draw this shot as a picture, then move it with code.' One shot at a time."),
          ("Save each clip by its name", "The name is in BRIEF.md: ep01-shot-01.mp4.")],
   label="LahLah Drama · Export, step 2, ChatGPT",
   x="Demonstration. Press Export in LahLah Drama and choose ChatGPT in step 2. Save the ChatGPT ZIP and copy the message. In ChatGPT choose GPT-6.3 Astra, start a new chat, attach the ZIP and paste the message. BRIEF.md inside the ZIP lists every shot, its prompt, the pictures to attach and the file name. "
     "The screen says that ChatGPT makes video clips only when a video app is connected. This course does not need one: ask ChatGPT to draw each shot as a still and move it with code. A connected video app, such as Higgsfield, gives moving people but needs its own paid plan and credits."),
 results=dict(t="With a Sheet and Without: Three Shots from the Course Test", s="All three came from five-part prompts in ChatGPT. Only one had every reference picture attached.",
   items=[("gpt-frame-01.jpg", "Shot 1 · version 3", "Tin sheet attached, her sleeves described. The right tin and one clear gap."),
          ("gpt-frame-04.jpg", "Shot 4 · no sheet for him", "The lanyard and folder follow the prompt. His face was chosen by the model."),
          ("gpt-frame-06.jpg", "Shot 6 · all three sheets", "Her face, hair, shirt and watch match her sheet.")],
   tip="The blank paper in Shot 4 is on purpose. The words are typed in LahLah Video.",
   src=_SRC,
   x="Demonstration. Three frames from the course test. Shot 1 had the tin sheet attached and shows the right tin with one clear gap. Shot 4 was made with no character sheet for Darren: the lanyard, the folder and the blank paper follow the prompt, "
     "but the model chose his face, and nothing makes it choose the same face next time. Shot 6 had all three sheets and kept Mei Lin and the tin the same. Anyone who appears twice needs a sheet. The paper in Darren's hand is blank on purpose, because readable words are typed in the editor."),
 edit_table=dict(k="table", t="Three Ways to Edit the Same Episode", s="Start with LahLah Video. The other two are there when you need them.",
   head=["Route", "What you do", "Best for"],
   body=[("LahLah Video (the course route)", "Press one button in LahLah Drama; the clips, captions and end card arrive in order. You trim, mix and finish", "Every learner. The labs and the Practical Exam show this route"),
         ("CapCut, by hand", "Import the clips and voice files, build the 9:16 timeline yourself, add captions, mix and export", "Anyone who already knows CapCut or cannot install LahLah Video"),
         ("Entirely in ChatGPT", "ChatGPT writes and runs code from your edit decision list: cuts, captions, sound, freeze and export", "A rough cut in minutes. You still watch and listen to every cut")],
   colw=[3.0, 5.6, 3.5],
   tip="Whatever the route, the edit decision list records every cut and its reason. The checker reads the list, not the tool.",
   x="Three routes lead to the same episode. The course route is LahLah Video, the free course editor: one button in LahLah Drama sends the clips, the captions and the end card to the timeline in order, and you do the editing. "
     "CapCut is a good second choice if you know it already; you build the timeline by hand. Or ask ChatGPT to cut a first version with code from your edit decision list. In the course test it said plainly that it could not judge the sound by ear, so in every route you check each cut."),
)
TOOL["lab5_tools"] = " or ChatGPT with the micro-drama-edit skill"
TOOL["lab4_start"] = dict(
 body="In LahLah Drama open Prompts and press Rebuild from the shot list. Read the draft for each shot. Then press Export, choose ChatGPT in step 2, press Save the ChatGPT ZIP and unzip it. "
      "BRIEF.md holds the whole series: every shot with its prompt, the pictures it needs and its file name. It also says which pictures are not drawn yet: you make those next.",
 expect="A folder with START-HERE.txt and BRIEF.md, and one prompt for every shot marked 'generate'. Compare the Shot 1 prompt with the one in the step below: which lines are the same?")

# --- version 4 (three topics) ---
TOOL["tools_short"].update({3: 'ChatGPT for the pictures · LahLah Drama · a spreadsheet', 4: "ChatGPT for shots, moves and sounds · LahLah Drama's pack · a spreadsheet"})
TOOL.update(lab3_tools='LahLah Drama for the script, shots, prompts and pack · ChatGPT with GPT-6.3 Astra to draft the script and draw the sheets (the chatgpt-reference-sheets skill does the same steps) · a spreadsheet',
 lab3_signin="Sign in to ChatGPT and choose GPT-6.3 Astra (Plus, Pro, Business, Enterprise or Edu plan). Start one chat called Kueh Heiress and draw every sheet in it: tomorrow you film in the same chat. This lab uses 3 or 4 pictures. No such plan? Pair with a neighbour, or use the trainer's test assets.",
 lab4_signin='Open your ChatGPT chat Kueh Heiress, the one that holds your sheets, and check it still says GPT-6.3 Astra. This lab uses about 4 to 6 pictures.',
 lab4_scenario='Your Pre-Production Pack is locked. Today ChatGPT films it: a still first, then a move made with code. You attach the character set and the location set, paste one prompt per shot, judge each picture against its row, change one thing and log it. Your class records the voices.',
 lab4_start=dict(body='In LahLah Drama open Film the shots, under 2 Production. Choose ChatGPT, press Download everything for ChatGPT and unzip the file. BRIEF.md holds the whole series: every shot with its prompt, the pictures it needs and its file name. The pictures sit in character-set and location-set. Put TinSheet in the same folder.',
  expect='One folder with the brief, the character set and the location set. No shot says a picture is missing. If one does, go back to that shot before you draw it.'))
