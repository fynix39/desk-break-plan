"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one original seven-day desk-break plan (office workers, one
routine a day, five minutes or less, no equipment) to /output/entry.txt.
Deterministic: the same fixed text is written on every run.
"""

import os

TEXT = (
    "Seven-Day Desk-Break Plan \u2014 5 minutes a day, no equipment. "
    "Sit tall, move slowly, never force a stretch; stop if it hurts. "
    "End each day with 3 breaths (in 4 counts, out 6).\n"
    "\n"
    "Mon 10:30 \u2014 Neck reset: chin tucks x5 (hold 5s), slow neck turns x3 each way, "
    "shoulder rolls x10 back.\n"
    "Tue 11:00 \u2014 Eyes & shoulders: look 20 ft away 20s, blink x10, "
    "shoulder shrugs x10, arm circles x5 each way.\n"
    "Wed 14:00 \u2014 Posture: squeeze shoulder blades 5s x5, chest opener "
    "(hands behind back) hold 15s, seated twist 15s each side.\n"
    "Thu 10:30 \u2014 Back: seated cat-cow x5 (arch, then round your back), "
    "arms overhead hold 10s, side bends 10s each side.\n"
    "Fri 15:00 \u2014 Eyes & neck: 20-20-20 rule x3 (look 20 ft away, 20s), "
    "palm eyes 15s, chin tucks x5, ear-to-shoulder 15s each side.\n"
    "Sat 11:00 \u2014 Stand & move: calf raises x10, hip circles x5 each way, "
    "wrist circles x10, shake hands 10s.\n"
    "Sun 16:00 \u2014 Breathe & reset: 4-count in, 6-count out x5, shoulder rolls x10, "
    "neck turns x3 each way, seated twist 15s each side."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
