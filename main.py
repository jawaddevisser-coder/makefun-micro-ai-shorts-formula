"""Best AI Shorts Formula entry: writes the one-line formula to entry.txt.

The single line packs the whole formula: a 0-2s hook that locks attention
("My AI farmed while I slept"), a word-by-word caption system with a
yellow highlight on money/times, retention beats at 02:00/03:30/05:00 with
one fail at 20s and a balance reveal at 26s, a fixed tool chain
(Runway + ElevenLabs + CapCut auto-caps), and a series rule (same hook,
new loop) so the format repeats without re-shooting the hook.

Stdlib only. Never writes to the repository folder first: it tries
MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then the script directory.
"""
import os

LINE = (
    "HOOK 0-2s: alarm 06:00, balance up, 'My AI farmed while I slept"
    "-what did it do?' CAPTIONS: word-by-word Anton white, yellow "
    "$/times, low. BEATS: 02:00/03:30/05:00, 20s one fail, 26s "
    "balance+'tomorrow?' CHAIN: Runway+ElevenLabs 1.0x+CapCut "
    "auto-caps. SERIES: same hook, new loop."
)


def _output_candidates():
    """Output locations in priority order: env override, grader dir,
    then the script directory as a last resort for local runs."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    return candidates


def main():
    # Normalize any accidental leading/trailing whitespace from the
    # multi-part literal so the file holds exactly one clean line.
    text = LINE.strip() + "\n"
    for path in _output_candidates():
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate location")


if __name__ == "__main__":
    main()
