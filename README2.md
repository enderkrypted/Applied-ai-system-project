🎮 Glitchy Guesser — Applied AI System

A number guessing game originally built in Module 1 and extended into a full applied AI system with reliability testing, logging, and guardrails.

📌 Original Project

This project is an extension of the Game Glitch Investigator from Module 1. The original project was a Streamlit number guessing game that was intentionally filled with bugs making it unplayable. The goal was to identify and fix all the bugs across the codebase. The original game had broken hints, corrupted scoring, and a secret number that changed on every button click.

📋 Title and Summary

Glitchy Guesser — Applied AI System is a fully debugged and reliability-tested number guessing game. The player guesses a secret number within a limited number of attempts across three difficulty levels. The system now includes automated testing, a reliability runner that simulates 100 games, a logger that records every guess and outcome, and guardrails that block invalid inputs before they can break the game.

## 🗺️ Architecture Overview

The Glitchy Guesser system is organized into six main components that work 
together to create a reliable and fully tested number guessing game. When a 
player types a guess it first goes through the Guardrails which is built in 
guardrails.py and acts as the first line of defense by blocking negative numbers, 
numbers outside the valid range for the chosen difficulty, and any corrupted 
score values before they can reach the game logic. If the input passes the 
guardrails it then goes through the Input Validator which is the parse_guess 
function in logic_utils.py that checks whether the input is actually a number 
and converts it to an integer. Once validated the guess reaches the Game Logic 
which is the check_guess function that compares the guess to the secret number 
and returns whether it was too high, too low or correct along with a hint 
pointing the player in the right direction. The result then goes to the Score 
Updater which is the update_score function that adds points for a correct guess 
or deducts points for a wrong one. Every single guess, outcome, score change and 
error throughout this entire process is recorded automatically by the Logger 
which writes timestamped entries to a log file called game_log.txt so there is 
always a full record of what happened and when. Finally sitting above all of this 
is the Reliability Runner which is reliability_runner.py — a script that simulates 
100 full games automatically without a human playing, checks that hints always 
point the correct direction, checks that scoring never corrupts, and prints a full 
report at the end proving the system behaves consistently under real conditions.

⚙️ Setup Instructions

Step 1 — Clone the repo

bash
git clone https://github.com/enderkrypted/Applied-ai-system-project
cd applied-ai-system-project

Step 2 — Install dependencies

bash
pip install streamlit pytest

Step 3 — Run the game

bash
streamlit run app.py

Step 4 — Run the unit tests

bash
pytest test_logic_utils.py -v

Step 5 — Run the reliability runner

bash
python reliability_runner.py


💬 Sample Interactions

Example 1 — Guess too high

Player types: 80
Game response: 📉 Go LOWER!
Score: -5

Example 2 — Guess too low

Player types: 10
Game response: 📈 Go HIGHER!
Score: -10

Example 3 — Correct guess

Player types: 42
Game response: 🎉 Correct!
Score: +70
Balloons appear and game ends

Example 4 — Invalid input caught by guardrails

Player types: -5
Game response: ❌ Negative numbers are not allowed. Try again.
Error logged to game_log.txt

Example 5 — Out of range input caught by guardrails

Player types: 500 (on Easy mode where range is 1-20)
Game response: ❌ Your guess is too large. The range is 1 to 20.
Error logged to game_log.txt


🏗️ Design Decisions

Why split logic into logic_utils.py? Keeping the game logic separate from the Streamlit UI makes it easier to test each function independently without having to run the full app. It also makes the code cleaner and easier to maintain.

Why use session state? Streamlit reruns the entire script every time a button is clicked. Without session state the secret number would change on every click making it impossible to win. Session state keeps the secret number stable for the whole game.

Why build a reliability runner instead of just unit tests? Unit tests check if individual functions work correctly in isolation. The reliability runner checks if the whole system works correctly when everything runs together across 100 simulated games. Both are needed because a function can pass unit tests but still break when combined with other functions.

Why add guardrails on top of parse_guess? parse_guess already checks if the input is a number but it does not check if the number is within the valid range for the current difficulty. Guardrails add that extra layer of protection and log every bad input so we can track what went wrong and when.

🧪 Testing Summary
Test Type	Tool	Result
Unit Tests	pytest	18/18 passed
Reliability Testing	reliability_runner.py	100/100 games completed
Hint Consistency	reliability_runner.py	800/800 checks passed
Score Consistency	reliability_runner.py	0 errors found
Bad Input Handling	guardrails.py	All invalid inputs caught and logged

What worked:

All 18 unit tests passed on the first run after fixing the bugs
The reliability runner confirmed hints and scoring were consistent across all 100 games
The logger correctly recorded every guess and error to the log file
Guardrails caught every invalid input before it could reach the game logic

What didn't work:

The win rate in the reliability runner was only 16% because the AI guesses randomly within the range rather than using a smart strategy like binary search
The NotImplementedError in logic_utils.py caused the game to crash until the placeholder code was replaced with the real functions

What I learned:

Splitting logic into separate files makes testing much easier
Session state is essential for any Streamlit app that needs to remember things between button clicks
Reliability testing catches problems that unit tests miss because it tests the whole system working together

## 💭 Reflection

Expanding this app from a simple broken guessing game into a full system taught 
me a lot about how real software projects are actually structured. I learned that 
splitting code into separate files like logic_utils.py, logger.py, and guardrails.py 
makes everything easier to manage because each file has one job and you always know 
where to look when something needs to be changed. Before this project I would have 
just put everything in one file and not thought twice about it. I also learned that 
adding logging to an app changes how you think about it because instead of just 
seeing if something works you can actually see a full record of every single thing 
that happened which makes finding problems way easier. Building the guardrails taught 
me to think about the app from the user's perspective and ask what could someone do 
wrong here instead of just assuming people will use it correctly. The reliability 
runner was the biggest thing I learned from because I never knew you could simulate 
a game automatically and run it 100 times just to prove it works consistently. That 
completely changed how I think about testing because before I thought testing just 
meant running the app and seeing if it looked right but now I know real testing means 
proving the system behaves correctly every single time not just when you are watching it.

## 🔗 Portfolio Artifact

**GitHub Repository:** https://github.com/enderkrypted/Applied-ai-system-project

**What this project says about me as an AI engineer:**

This project shows that I can take a broken piece of code and turn it into a 
fully tested and reliable system. I did not just fix the bugs and call it done 
— I went further by building a logger that tracks everything the game does, 
guardrails that protect the game from invalid inputs, and a reliability runner 
that proves the system works correctly across 100 simulated games. Working 
through 9 bugs one by one and then expanding the app into a full system showed 
me that being an AI engineer is not just about writing code that looks right 
— it is about proving it works, documenting it clearly, and thinking about what 
could go wrong before it does. I used AI as a tool to help me debug and build 
but I always verified the results myself which taught me that the most important 
skill in AI engineering is knowing when to trust the AI and when to check its 
work yourself.

🖥️ Reproducible Execution Evidence
Running the Game
bash
$ streamlit run app.py

  Local URL: http://localhost:8501
  Network URL: http://192.168.1.1:8501
Running the Unit Tests
bash
$ pytest test_logic_utils.py -v

=========================================================== test session starts ============================================================
platform win32 -- Python 3.13.1, pytest-9.1.1
collected 18 items

test_logic_utils.py::test_easy_range PASSED                                                                                           [  5%]
test_logic_utils.py::test_normal_range PASSED                                                                                         [ 11%]
test_logic_utils.py::test_hard_range PASSED                                                                                           [ 16%]
test_logic_utils.py::test_unknown_difficulty_fallback PASSED                                                                          [ 22%]
test_logic_utils.py::test_parse_valid_number PASSED                                                                                   [ 27%]
test_logic_utils.py::test_parse_empty_string PASSED                                                                                   [ 33%]
test_logic_utils.py::test_parse_none PASSED                                                                                           [ 38%]
test_logic_utils.py::test_parse_decimal PASSED                                                                                        [ 44%]
test_logic_utils.py::test_parse_letters PASSED                                                                                        [ 50%]
test_logic_utils.py::test_check_guess_correct PASSED                                                                                  [ 55%]
test_logic_utils.py::test_check_guess_too_high PASSED                                                                                 [ 61%]
test_logic_utils.py::test_check_guess_too_low PASSED                                                                                  [ 66%]
test_logic_utils.py::test_check_guess_hint_too_high PASSED                                                                           [ 72%]
test_logic_utils.py::test_check_guess_hint_too_low PASSED                                                                            [ 77%]
test_logic_utils.py::test_score_win PASSED                                                                                            [ 83%]
test_logic_utils.py::test_score_too_high_deducts PASSED                                                                              [ 88%]
test_logic_utils.py::test_score_too_low_deducts PASSED                                                                               [ 94%]
test_logic_utils.py::test_score_minimum_points_on_win PASSED                                                                         [100%]

============================================================ 18 passed in 0.43s ============================================================
Running the Reliability Runner
bash
$ python reliability_runner.py

==================================================
  🧪 Reliability Runner Starting
  Simulating 100 games...
==================================================

==================================================
  📊 Reliability Report
==================================================
  Total Games Simulated : 100
  Total Wins            : 16
  Total Losses          : 84
  Win Rate              : 16.0%

  🎯 Reliability Checks:
  ✅ Hints always correct: 800/~800 checks passed
  ✅ Scoring always consistent: no errors found

  📈 Breakdown by Difficulty:
  Easy: 10/34 wins
  Normal: 4/33 wins
  Hard: 2/33 wins

  📝 Full log saved to: reliability_log.txt
==================================================

  🎉 ALL RELIABILITY CHECKS PASSED!
==================================================

Example Inputs and Outputs

Valid guess — Too High

Input:  80
Output: 📉 Go LOWER!
Score:  -5

Valid guess — Too Low

Input:  10
Output: 📈 Go HIGHER!
Score:  -10

Valid guess — Correct

Input:  42
Output: 🎉 Correct!
Score:  +70
Result: You won! The secret was 42. Final score: 70

Invalid input — Negative number

Input:  -5
Output: ❌ Negative numbers are not allowed. Try again.
Logged: [2026-08-04 03:29:34] ERROR: Guardrail triggered: Negative number entered (-5)

Invalid input — Out of range on Easy mode

Input:  500
Output: ❌ Your guess is too large. The range is 1 to 20.
Logged: [2026-08-04 03:29:34] ERROR: Guardrail triggered: Guess 500 is above maximum 20

Invalid input — Letters

Input:  abc
Output: That is not a number.

### 🤖 AI Feature — Reliability Testing System
This is the core AI feature of this project. The reliability runner simulates 
100 games automatically and proves the system gives consistent answers every 
single time. This is the "script that checks if your AI gives consistent answers" 
as required by the project specification.

