# Breach Run: Interview Prep Mode (Plan)

Status: **planning only, nothing built yet.**
Part of Skill Forge, next to the Security+ practice test.

---

## 1. Concept

A roguelike run through rooms. Each room is an interview challenge. Beat a room and you earn **Credits**; spend them at the **Merchant** between rooms on help for the rooms ahead. Miss a room and you lose a **life**. Lose every life and the run ends.

Goal: practise **typing real code** in C++, Python and Java, plus everything else an interview asks: system design, judging AI code, behavioural answers, SQL, object-oriented design and more.

**Rule:** the Merchant sells help, never full answers. Only *Skip room* gets you past a room without solving it.

---

## 2. Before a run

| Choice | Options |
|---|---|
| **Language** | Python, C++ (first); Java (added later) |
| **Difficulty** | Easy / Normal / Hard (section 4) |
| **Focus** (optional) | Mixed (default), or weight toward: Coding, System design, Behavioural, SQL, Security |

---

## 3. The run loop

```
Setup → Floor 1 → Merchant → Floor 2 → Merchant → Floor 3 → Merchant → BOSS → Run summary
          (each floor = 3–5 rooms, Merchant visit after every room)
Miss a room → lose 1 life → 0 lives = run over (keep XP, see what you missed)
```

- Floor 1 is easier, floor 2 is interview-level, floor 3 mixes in harder problems.
- A full run is about 12–15 rooms plus a boss, roughly 30–45 minutes.
- The run summary lists every miss, which goes to the shared **Review missed** and **Flashcards** screens.

---

## 4. Difficulty

| | Easy | Normal | Hard |
|---|---|---|---|
| Lives | 5 | 3 | 2 |
| Share of Code rooms | ~30% | ~45% | ~60% |
| Problem level | Warm-ups | Interview-level | Harder interview problems |
| Merchant prices | Low | Normal | High |
| Submits per Code room | Unlimited test runs, 3 submits | Unlimited test runs, 3 submits | Unlimited test runs, 2 submits |
| Mock Interview boss timer | Off | 45 min | 30 min |

---

## 5. Room types

### Core rooms

| Room | What you do | Answer checked by |
|---|---|---|
| **Code** | Type a real function in the chosen language. Test cases run and pass one by one. | Running the code against tests (section 9) |
| **Architecture** | System design: drag parts (cache, queue, load balancer, database, CDN) into a diagram, or pick the fix for a bottleneck | The right parts in the right places, or the right choice |
| **AI Review** | 2–3 "AI-generated" solutions to one problem: pick the fastest, the buggy one or the insecure one | Multiple choice |
| **Blueprint** (object-oriented design) | Parking lot, elevator, library system: pick the classes, their fields and how they connect | Matching against the answer key |
| **Story** (behavioural) | "Tell me about a time…": pick the strongest STAR answer, or put a STAR answer's parts in order | Multiple choice or ordering |
| **Break It** (edge cases) | You get a working-looking solution: pick the inputs that crash it or give a wrong answer | Multiple select |

### Quick rooms (30–90 seconds, a breather between heavy rooms)

| Type | Example |
|---|---|
| **Big-O** | Pick the time and space complexity |
| **Predict the output** | What does this print? |
| **Spot the bug** | Click the broken line |
| **SQL** | Predict a query's result, or pick or fix the query |
| **Concurrency** | Find the race condition or deadlock (C++, Java) |
| **Language specifics** | C++: pointers vs references, RAII, the STL, memory leaks. Python: mutable defaults, generators, the GIL. Java: `equals`/`hashCode`, garbage collection |
| **APIs and networking** | HTTP status codes, REST, "what happens when you type a URL" |
| **Git and Linux** | Which command undoes a commit? What does `chmod 644` mean? |
| **Security** | Pulls from the Security+ bank, or "find the vulnerability" in code |

### Steps wrapped around every Code room (how real interviews flow)

1. **Clarify** (before coding): pick the 2 questions worth asking, such as "Can the input be empty?" or "Is it sorted?". Getting them right earns bonus Credits.
2. **Code**: type and run.
3. **Complexity check** (after passing): state your solution's Big-O. Getting it right earns bonus Credits.

---

## 6. Bosses (one per run, at the end)

Bosses are multi-stage. Each missed stage costs a life.

| Boss | Stages |
|---|---|
| **Build It** (example: LRU cache) | Pick the data structures → code `get` → code `put` → fix a planted bug |
| **Scale It** (system design) | Design a URL shortener → handle 10× the traffic → fix the single point of failure |
| **Mock Interview** (the final boss) | Clarify → code → complexity check → the interviewer's twist follow-up ("Now do it in O(1) space") → a behavioural question. Uses the timer from section 4. |

---

## 7. Credits and the Merchant

### Earning

| Source | Credits |
|---|---|
| Quick room | 10 |
| Story, Break It, AI Review | 15 |
| Architecture, Blueprint | 20 |
| Code room | 30 (easy) / 45 (medium) / 60 (hard) |
| Clarify bonus / Complexity bonus | +10 each |
| Streak | ×1.5 at 3 rooms in a row, ×2 at 5 |
| First-try Code pass | +15 |

### Merchant stock (prices go up about 25% each floor)

| Item | Price (floor 1, Normal) | Effect |
|---|---|---|
| Nudge | 15 | A one-line hint |
| Reveal a test | 20 | Shows one hidden test case your code fails |
| Pseudocode | 40 | The steps in plain English |
| 50/50 | 25 | Removes half the wrong choices (non-code rooms) |
| Half the code | 80 | The first half of the solution, typed in for you |
| Extra submit | 30 | +1 submit for the next Code room |
| Extra life | 100 | +1 life |
| **Skip room** | 150 | Pass the room with no reward |

The Merchant offers a random 4–5 of these each visit. Credits left at the end of the run convert to XP.

---

## 8. Progress outside runs

- **XP per skill:** Arrays, Strings, Hashing, Two pointers, Trees, Graphs, DP, SQL, System design, OOP design, Behavioural, Concurrency, Security, AI review.
- **Skill map** that fills in as skills level up.
- **Daily run** with a fixed seed, so everyone gets the same rooms, plus a streak counter.
- **Saved stats** follow the Security+ pattern: missed IDs, per-skill accuracy, run history (date, difficulty, floor reached, XP).
- Missed rooms go to **Review missed** and **Flashcards**, using the same screens as Security+.

---

## 9. Running typed code

| Option | Pros | Cons |
|---|---|---|
| **A. Local compilers** (recommended to start) | Free, offline, all three languages | Windows/desktop build only; needs Python, a C++ compiler and a JDK installed |
| B. Python in the browser | Works on the web build | Python only |
| C. Online code-runner service | Every language, every platform | Needs internet, maybe an account or fees; code is sent to a third party |

Plan: **A first** (Python + C++), add Java once a JDK is installed, then consider B for the web build.
Each run gets a time limit, and runs in a temporary folder.

---

## 10. Theme reskins

| | Neon | Terminal | Forest |
|---|---|---|---|
| Story | Breaking into a corporate mainframe | Hacking console; each room is a locked system | Exploring a cave toward the boss at the bottom |
| Rooms | Firewall layers | Locked servers | Cave chambers, a block breaks when cleared |
| Lives | Shield cells | Connection strength | Hearts |
| Credits | Credits | Bitcoin-style "bits" | Gems |
| Merchant | Shady data broker | Black-market terminal | Travelling trader |

---

## 11. Content file format (draft)

One JSON list per file in `assets/data/`, like the Security+ bank. Shared fields:
`id`, `track` (`coding`, `design`, `behavioral`, `sql`, `security`), `type`, `skill`, `difficulty` (1–3), `prompt`, `explanation`, `hint`, `pseudocode`.

| `type` | Extra fields |
|---|---|
| `code` | `languages: { "python": { "starter", "solution", "halfCode" }, "cpp": {…}, "java": {…} }`, `tests: [{ "input", "expected", "hidden" }]`, `clarify: { "choices", "answers" }`, `complexity: { "choices", "answer" }` |
| `architecture` | `parts`, `slots`, `answer` (part per slot), or `choices` + `answer` |
| `ai_review` | `solutions: [{ "label", "code" }]`, `ask` (`fastest` / `buggy` / `insecure`), `answer` |
| `blueprint` | `classes`, `relations`, `answer` |
| `story` | `question`, `choices` or `parts` (to order), `answer` |
| `break_it` | `code`, `inputs`, `answers` (the inputs that break it) |
| `big_o`, `predict_output`, `spot_bug`, `sql`, `concurrency`, `lang_trivia`, `api`, `git_linux` | `code` (optional), `choices`, `answer` (a line number for `spot_bug`) |
| `boss` | `stages`: a list of rooms of any type above |

Example (`predict_output`):

```json
{
  "id": "py-tp-012",
  "track": "coding",
  "type": "predict_output",
  "skill": "Two pointers",
  "difficulty": 1,
  "language": "python",
  "prompt": "What does this print?",
  "code": "nums = [1, 2, 3, 4]\nl, r = 0, len(nums) - 1\nwhile l < r:\n    nums[l], nums[r] = nums[r], nums[l]\n    l += 1; r -= 1\nprint(nums)",
  "choices": ["[4, 3, 2, 1]", "[1, 2, 3, 4]", "[4, 2, 3, 1]", "Error"],
  "answer": 0,
  "explanation": "Swaps from both ends toward the middle, so the list is reversed.",
  "hint": "How many times does the loop run for 4 items?"
}
```

---

## 12. Suggested build order

1. Run engine: floors, rooms, lives, Credits, run summary (using Quick rooms only)
2. Merchant screen and items
3. Difficulty setup screen
4. Code room + local runner for Python, then C++
5. Clarify and Complexity steps around Code rooms
6. AI Review, Break It, Story rooms
7. Architecture and Blueprint rooms (drag and drop)
8. Bosses, ending with Mock Interview
9. Skill XP, skill map, daily run
10. Theme reskins for the run screens
11. Java support
12. Grow the content in every room type

---

## 13. Open decisions

1. Mixed runs (Security+ rooms can appear) or separate runs per track? *Current plan: mixed by default, with a Focus option.*
2. Can a run be saved and resumed, or always finished in one sitting?
3. Who writes the content: you, me (a starter set of about 40 rooms), or both?
4. Which C++ compiler: install g++ (MinGW), or use the one in Visual Studio?
5. Speed bonus for fast answers: yes or no?
