"""Document Version Control Record rows shared by the Lesson Plan and the Learner Guide.
One row per version, about 250 characters at most (detail goes in courseware/CHANGELOG.md)."""
import course_data as C

VERSIONS = [
    ("1.0", "24 December 2026",
     "ChatGPT Edition, built from the main course v3.0 (same outcomes, topics, timings and assessment). ChatGPT with GPT-6.3 Astra draws the pictures, moves each still with code "
     "and makes the sounds; the class records the voices.", C.TRAINER),
    ("1.1", "25 December 2026",
     "Real app screens replace four drawn or text slides: character sheets and locations from LahLah Drama (Topic 4), sound layers and effects from LahLah Video (Topic 5). Slide numbers, labs and assessment unchanged.", C.TRAINER),
    ("2.0", C.VERSION_DATE,
     "Now three topics: Pre-Production, Production, Post-Production; no content removed. Lab 3 ends with the Pre-Production Pack: character set, location set, a prompt for every shot. Quality check, covers, credits. "
     "A quiz per topic. Practical Exam: three tasks.", C.TRAINER),
]
assert VERSIONS[-1][0] == C.VERSION.lstrip("v"), "add a VERSIONS row for the new course_data.VERSION"
assert all(len(r[2]) <= 260 for r in VERSIONS)
