"""Print one funny line: an alarm clock's excuse for not waking its owner.

Candidate pool (18 angles) and internal pairwise tournament, judged on
alarm-clock specificity, surprise, and strength of the clock's own voice:

 1. Snooze custody      "I rang at 7; you slapped snooze nine times, so I
                         took the hint and let your dreams file for custody."
 2. Thrown / comp       "You threw me across the room Tuesday, so at 7 I
                         stayed in the corner and called it workers' comp."
 3. Dead battery        "My battery died at 6:59 - even I would rather
                         flatline than face your 7 a.m. personality."
 4. Mercy / dread       "I saw your face at 7 and chose mercy; nobody should
                         start a day that looks like a hostage photo."
 5. PM not AM           "You set me for 7 p.m., genius; I'm an alarm clock,
                         not a time machine with bells."
 6. Strike              "We're on strike until you stop hitting snooze like
                         it owes you money."
 7. Dream wedding       "I did ring - inside your dream, where you promoted
                         me to wedding bells and married a pillow."
 8. Quiet quitting      "I've quietly quit: nine snoozes a day is not a job,
                         it's a hostage negotiation."
 9. Cat knocked me      "Your cat knocked me face-down at 3 a.m.; I spent 7
                         screaming into carpet like a muffled fire drill."
10. Volume whisper      "You turned my volume to whisper, then acted
                         betrayed - I'm a clock, not your conscience."
11. Flinched first      "Every 7 a.m. you throw me; today I flinched first."
12. Love language       "You press snooze like 'five more minutes' is a love
                         language; I finally took it literally forever."
13. Swamp creature      "I rang, saw you rise like a swamp creature, and hit
                         my own snooze."
14. Existential hands   "My hands were at 7, my heart wasn't in it - you've
                         snoozed me into an existential crisis."
15. Joined the nap      "You looked so peaceful I joined you; call it a
                         two-person nap with one employee."
16. Concussion bell     "After yesterday's flight into the wall, my 7 a.m.
                         bell now identifies as a concussion."
17. Restraining order   "I rang nine times; on the tenth, even my snooze
                         button asked for a restraining order."
18. Divorce / pillow    "I rang at 7, you snoozed me nine times, so I filed
                         for divorce and let the pillow keep you."

Tournament: dream-wedding (7) beats PM/AM (5) on surprise; thrown/comp (2)
beats cat-carpet (9) on first-read clarity; restraining order (17) beats
quiet-quitting (8) on concrete snooze detail; divorce/pillow (18) beats
snooze-custody (1) as the sharper relationship twist. Semifinals: (2) beats
(7) because the excuse for silence is causal and physical, not just surreal;
(17) beats (18) on quotability. Final: (2) beats (17) - being thrown across
the room is the most alarm-clock-specific grievance, and workers' comp is
the sharpest institutional twist on it.

Revision stage 1 (below, v1): keep the causal chain in one breath.
Revision stage 2: sharpen the silence pun and trim filler words.
"""

import os

LINE = (
    "You threw me across the room for ringing yesterday, so at 7 a.m. "
    "I stayed in the corner, silently filing for workers' comp."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
