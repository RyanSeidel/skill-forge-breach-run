# Skill Forge: Breach Run

An interview-prep roguelike: 3 floors of rooms and a boss. Clarify problems,
type real Python and C++ that runs against tests, name the Big-O, review AI
code, answer system design and behavioral questions. Lives, a streak, and a
Merchant between rooms.

- Rooms live in `assets/breach/` (every `.json` file there is loaded).
- `tool/breach/` holds the Python that generates them:
  - `gen_breach.py` writes the hand-written rooms.
  - `algos_*.py` + `gen_algos.py` write the 103 algorithm rooms, and
    `verify_algos.py` checks every solution passes and every starter fails.
- Code rooms need Python and/or a C++ compiler on the PC (Windows app).
- Music: the note button in the top-right corner of every screen mutes or
  unmutes the music at any time, even mid-run, and the choice is saved.
  Settings on the home screen has the music and sound-effect volumes.

The look and feel (themes, backgrounds, music, buttons) comes from the shared
[`forge_ui`](../skill-forge-ui) package, which must sit next to this folder:

```
GitHub/
  skill-forge-ui/              <- shared package
  skill-forge-security-plus/   <- the other game
  skill-forge-breach-run/      <- this game
```

Run it: `flutter run -d windows`
