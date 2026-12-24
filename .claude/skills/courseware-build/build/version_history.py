"""Document Version Control Record rows shared by the Lesson Plan and the Learner Guide.
One row per version, about 250 characters at most (detail goes in courseware/CHANGELOG.md)."""
import course_data as C

VERSIONS = [
    ("1.0", C.VERSION_DATE,
     "ChatGPT Edition, built from the main course v3.0 (same outcomes, topics, timings and assessment). ChatGPT with GPT-6.3 Astra draws the pictures, moves each still with code "
     "and makes the sounds; the class records the voices.", C.TRAINER),
]
assert VERSIONS[-1][0] == C.VERSION.lstrip("v"), "add a VERSIONS row for the new course_data.VERSION"
assert all(len(r[2]) <= 260 for r in VERSIONS)
