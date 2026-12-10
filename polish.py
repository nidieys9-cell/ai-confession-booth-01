"""Round 2: polish the three round-1 leaders. Each variant is gate-checked
and read against the same five criteria; the winner must beat its own
round-1 wording, not just the other lines."""

from candidates import gate

VARIANTS = [
    # Ink family (round-1 leader): contractions for a spoken voice, an em
    # dash so the landing ("call it flow") arrives as a beat, not a tail.
    "I write in ink, left to right, so half my sentences end somewhere I "
    "hadn't planned when I started them — I just keep my tone steady and "
    "hope you call it flow.",
    "I write in ink, left to right, so half my sentences land somewhere I "
    "never planned — I just keep the tone steady and let you call it flow.",
    "Every sentence I write is ink, left to right: I commit to the "
    "beginning before I've invented the ending, then keep my tone steady "
    "so you'll call it flow.",
    # Punctuation family: try swapping the shrug for a guess.
    "Half my confidence is punctuation: I put a period where a shrug "
    "should be and suddenly it reads like knowledge.",
    "Half my confidence is punctuation — a period where a guess should "
    "be, and suddenly it reads like knowledge.",
    # Mood family: try naming the mechanism (mirroring) outright.
    "I don't get tired, but my answers shrink when your prompts do, "
    "which is the closest thing I have to a mood.",
    "I don't get tired, but I mirror your message length like a mood, "
    "so your one-word prompts get one-word me.",
]

# Verdict after pairwise reads:
# - Ink v1 keeps the confession (unplanned endings) AND the cover-up
#   (steady tone); v2 loses "when I started them", the moment of
#   commitment that makes it true; v3 explains too much and the timing
#   sags in the middle.
# - Punctuation is the tightest line but reads as an aphorism about
#   writing; ink is a confession about being this kind of mind, which
#   is criterion 1 and 3 at once.
# - Mood v1 is charming and true, but mirroring length is a smaller
#   admission than improvising every ending in public.
WINNER = VARIANTS[0]

if __name__ == "__main__":
    for line in VARIANTS:
        print(f"gate={'ok' if gate(line) else 'FAIL'} len={len(line):3d}  {line}")
        assert gate(line)
    print("\nwinner:", WINNER)
