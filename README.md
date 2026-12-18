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

## Later

Planned features, built one item at a time.

- [ ] **Choose problem types before a run.** A "Problems" section on the
  setup screen, under Language and Difficulty, saved like they are.
  - **Random (all)** is the default and works like today.
  - **Coding:** on or off, plus topic chips (Arrays, Trees, DP, Graphs...) to
    drill one weak spot.
  - **Interview:** System design, Behavioral, AI code review, Break it.
  - **Quick fire:** Big-O, Predict output, Spot the bug, SQL, Git/Linux,
    Security, APIs, Concurrency, Language trivia.
  - The chips show a live room count ("23 rooms match"). A run needs 12 rooms
    plus a boss. If too few rooms match, the rest are filled with related
    problems: Tries gets Trees and BST rooms, Behavioral gets AI review and
    Break it, SQL gets APIs and Concurrency. A note at the start of the run
    says what was added.
  - Bosses: add one boss per group (coding, interview, quick fire) so a
    narrow run still ends with a matching boss.
  - Rewards stay the same for every run.
- [ ] **Build mode, step 1 (code preview and notes).** For rusty coders: put
  the solution together one line at a time instead of typing it.
  - The build area shows the code so far, with the next slot highlighted.
  - Each step offers 3-4 lines. One is right; the others are realistic syntax
    slips: a missing `:` or `;`, `=` vs `==`, an off-by-one range, the other
    language's syntax (`push_back` in Python), wrong indentation.
  - A right pick drops in with a one-line note on what it does. A wrong pick
    explains why it's wrong, and you try again.
  - Each step is one line. Small pieces can be grouped into one step, so long
    DP solutions don't take too many clicks. In Python, indentation is part of
    the choice.
  - At the end, the real tests run, like a normal code room.
  - Data: `tool/breach/` splits each existing solution into steps and adds
    a note and wrong options for each. Wrong options come from rules, with
    hand-written ones for key lines. A check like `verify_algos.py` proves
    every wrong option really fails.
  - Two ways to use it:
    - **Syntax refresher** (setup screen): every code room of the run is a
      build room, and wrong picks are free.
    - **"Build it" button** (in any code room of a normal run): turns that
      one room into a build room, at a cost (e.g. a wrong pick costs a
      submit, or the room pays half credits).
- [ ] **Build mode, step 2 (follow the sample input).** A panel beside the
  code runs one sample input as you build. After each line, it shows what
  that line did, e.g. for `[1, 2, 3, 1]`: `seen = {1}`, then `n = 2`, then
  `1 in seen? yes -> returns True`. The generator computes the trace offline
  from the Python solution, so it is always correct. C++ reuses the same
  values. Start with the most common problems.
- [ ] Java: the setup screen offers it, but the code runner can't run Java
  yet. Either add Java support or hide the option.
- [ ] Later idea: a "fade" version. The second time you see a problem, some
  lines are blanks you type yourself instead of choices.
