# AI Interactions Log

> **Stretch features only.** Only fill in the sections that apply to stretch features you attempted. If you did not attempt a stretch feature, leave its section blank or delete it. This file is not required for the core project.

---

## Agent Workflow (SF8)

> Document your experience using an AI agent (e.g., Cursor Agent, Claude, Copilot) to make multi-step changes autonomously.

**What task did you give the agent?**

<!-- I had an AI-generated number guessing game called Glitchy Guesser that was full of bugs making it completely unplayable. I gave Claude the task of helping me spot the main issue of why the game wasn't working within the code and asked it to take the role of a software AI engineer to help me find the main areas filled with the bugs within the program  so that I could fix across the app.py file >

**What did the agent do?**

<!-- I had Read through certain functions of the app.py code to tell me what was causing the main errors so I could manually correct syntax errors, logic issues, or code causing errors after I debugged it I asked it to help me find any hidden errors I may of missed without my knowledge  -->

**What did you have to verify or fix manually?**

<!-- The agent made certain mistakes with regards to identifying certain mistakes and when I tried to fix it I ended up doing the opposite of what I was supposed to do so I had to manually go back in and fix some methods I messed up -->

---

## Test Generation (SF7)

> Document how you used AI to help generate or improve tests.

| Edge Case | Prompt Used | AI-Suggested Test | Did It Pass? | Your Reasoning |
|-----------|-------------|-------------------|--------------|----------------|
| | | | | |
| | | | | |
| | | | | |

--- 

## Linting & Style (SF9)

> Document your use of AI for linting or code style improvements.

**Prompt used:**

```
<!-- Paste the prompt you gave the AI

Fix my line spacing manual corrections and remove all indention errors, typos, and line issues and sort the code into chunks.   -->
```

**Linting output before:**

```
<!-- Paste relevant linter warnings/errors 
- Hard difficulty range was 1-50 making it easier than Normal
- Hints were reversed telling players to go the wrong direction
- Secret number converting to string on even attempts breaking win detection
- update_score returning None on odd wrong guesses corrupting the score
- Missing fallback return in get_range_for_difficulty causing app to crash
- Info message hardcoded to "1 and 100" regardless of difficulty selected
- Redundant if/else block doing the exact same thing on both branches
- All 4 logic functions duplicated across both app.py and logic_utils.py
- logic_utils.py still had raise NotImplementedError in all 4 functions-->
```

**Changes applied:**

<!-- Describe what you changed based on the AI's suggestions
Fixed all 9 bugs across app.py and logic_utils.py. Moved all 4 logic 
functions out of app.py into logic_utils.py and replaced them with a 
single import line. Fixed the info message to show the correct range 
using {low} and {high} instead of hardcoding 1 and 100. Removed the 
redundant if/else block and replaced it with one clean line. Replaced 
all raise NotImplementedError placeholders in logic_utils.py with the 
real working function code. -->

---

## Model Comparison (SF11)

> Compare two AI models on the same task.

**Task given to both models:**

<!-- Describe what you asked each model to do
 -->

| | Claude | ChatGPT |
|-|--------|---------|
| **Model name** | Claude | ChatGPT |
| **Response summary** | Found all 9 bugs across both files, fixed them and produced the corrected code ready to use | Explained what was wrong step by step in a way that was easy to follow and understand |
| **More Pythonic?** | Yes — produced cleaner refactored code and moved logic into logic_utils.py properly | Not as focused on clean structure |
| **Clearer explanation?** | Explanations were good but more focused on just fixing the code | Yes — broke down each bug in a way that was easier to understand as a beginner |

**Which did you prefer and why?**

<!-- I preferred Claude overall because it was better at actually spotting and identifying the bugs in my code. It helped with all 9 issues including ones I didnt even notice like the score returning None and the fallback return missing. However ChatGPT was better at explaining things step by step which made it easier to understand what was going wrong so I could fix it. If I had to pick one for debugging code I would use Claude but if I was trying to learn why something was broken I would use ChatGPT. -->
