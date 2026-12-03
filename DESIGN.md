# Design — the late-for-work excuse

## The line

> Sorry I'm late — my building's facial recognition decided I'm my own twin and called security.

94 characters, 96 bytes UTF-8, one line, no trailing newline, no
exclamation mark.

## Why this line, against the judge's brief (criteria in order)

1. **Really an excuse for being late.** It opens "Sorry I'm late" and
   names the workplace ("my building's"), so the lateness and the morning
   scramble are in the line itself, not implied.
2. **The twist lands.** One concrete mechanism — facial recognition —
   escalates twice in the last beat: first the system decides the speaker
   is their own twin (absurd mistaken identity), then it calls security
   (a real consequence, not a shrug). The laugh is the escalation, not a
   pun on the word "late".
3. **Sounds said at the office door.** First person, slightly defensive,
   straight-faced. A manager holding the door open hears an apology plus
   one specific, checkable detail, not a setup.
4. **Tight.** One sentence, no preamble the line cannot pay off. Every
   word earns its place: "building's" sets the workplace, "facial
   recognition" is the mechanism, "twin" is the turn, "security" is the
   payoff.
5. **Fresh angle.** Nothing from the banned or flooded lanes: no traffic,
   no alarm clock, no flat tyre, no dead battery, no oversleeping. A
   biometric system failing on identity is a modern, specific failure
   that could only happen today.

## What was rejected, and why

Eight candidates were written and judged pairwise under the brief
(see CANDIDATES.md). The nearest rival — the front door updating
overnight and forgetting its owner's face, forcing a window exit — lost
because its payoff is a chore (climbing) rather than an escalation, and
it needs a second clause to land. Lines about striking possessions,
ghosts in the lift, a smart fridge, a neighbour's drone, a cat on a
laptop, and a musical audition in the lift all lost on criterion 1 or 2:
they never name the lateness, or their twist is a single gag with no
second beat.

## Determinism

`main.py` writes a fixed string. No input, no clock, no randomness, no
network. Every run writes the same 96 bytes. Replay is verified by
running it twice and comparing sha256 (recorded in the build report).
