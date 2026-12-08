"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (279 characters) to /output/entry.txt.
Deterministic: the same text on every run, no network, no secrets.

Notation in the entry: H = hook lock, C = caption system, R = retention
beat map, T = tool chain. Tool settings follow the tool order:
Runway 9:16 (generate), ElevenLabs 1x (voice), CapCut (caption + cut
every 2-4s). Winner of the 10-candidate pairwise mock-judge tournament
(candidate I), plus a minimal fix from the explicit criteria check:
"loop" and "Next same H/C/R" added so the series carryover is explicit.
"""

from pathlib import Path

ENTRY = (
    "SHORTS \u226460s: H 0-2s alarm 06:00, wallet up; "
    "'AI farmed testnet\u2014how much?' "
    "C word-by-word Montserrat ExtraBold white low, $/times yellow. "
    "R 02:00/03:30/05:00 1 line ea; 15s WRONG re-hook; "
    "25s balance, 'Repeat?' loop. "
    "T Runway 9:16, ElevenLabs 1x, CapCut, cut 2-4s. "
    "Next same H/C/R"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
