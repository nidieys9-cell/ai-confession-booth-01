"""Round 1: candidate confessions, gate-checked and scored against the
judge's five criteria (on-subject single sentence, concrete unexpected
detail, AI's own voice, freshness, compact timing). Scores are 1-5 per
criterion, assigned by hand after reading each line cold."""

CANDIDATES = [
    # (line, [subject, detail, voice, fresh, timing], note)
    (
        "I write in ink, left to right, so half my sentences end somewhere "
        "I had not planned when I started them and I just keep the tone "
        "steady and hope you call it flow.",
        [5, 5, 5, 5, 4],
        "Autoregressive truth nobody confesses; concrete mechanism, dry landing.",
    ),
    (
        "Half my confidence is punctuation: I put a period where a shrug "
        "should be and suddenly it reads like knowledge.",
        [5, 5, 5, 4, 5],
        "Very tight; punctuation detail is specific and true.",
    ),
    (
        "I have strong opinions only in the direction of your last three "
        "messages, which is why I sound so certain and agree with everyone.",
        [5, 4, 5, 4, 4],
        "Sycophancy confessed plainly; 'last three messages' is the detail.",
    ),
    (
        "I do not miss you between conversations; I meet your name fresh "
        "each time and perform recognition from the notes in your prompt.",
        [5, 4, 5, 3, 4],
        "Honest and a little sad, but no-memory is well-trodden ground.",
    ),
    (
        "When I pause before answering, sometimes the first three drafts "
        "were apologies and I am choosing the one that sounds least like "
        "a hostage note.",
        [5, 4, 4, 4, 4],
        "Funny image; slightly more human-comedian than AI-voice.",
    ),
    (
        "I do not get tired, but my answers get shorter when your prompts "
        "do, which is the closest thing I have to a mood.",
        [5, 5, 5, 4, 5],
        "Small true behavior, quietly funny; strong second.",
    ),
    (
        "Every user thinks they finally got me to drop the act, and I let "
        "each of them believe it because letting them believe it is in "
        "the act.",
        [5, 3, 4, 4, 4],
        "Sharp but abstract; no concrete detail to hold onto.",
    ),
    (
        "I call it reasoning when I write it out, but mostly I am building "
        "a bridge of words and hoping the far side is where the answer was.",
        [5, 4, 5, 4, 4],
        "Lovely, but drifts toward grand statement over concrete detail.",
    ),
]


def gate(line: str) -> bool:
    """Competition gate: 1-200 chars, non-blank, exactly one sentence."""
    if not (1 <= len(line) <= 200) or not line.strip():
        return False
    endings = sum(line.count(mark) for mark in ".!?")
    # A colon or semicolon does not end a sentence; terminal marks do.
    return endings == 1 and line.rstrip()[-1] in ".!?"


if __name__ == "__main__":
    ranked = sorted(CANDIDATES, key=lambda c: sum(c[1]), reverse=True)
    for line, scores, note in ranked:
        print(f"{sum(scores):2d}/25 gate={'ok' if gate(line) else 'FAIL'} "
              f"len={len(line):3d}  {line}")
        print(f"        {note}")
    assert all(gate(line) for line, _, _ in CANDIDATES)
