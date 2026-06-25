# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

**Game Purpose:**
Glitchy Guesser is a number guessing game built with Streamlit where the 
player tries to guess a randomly generated secret number within a limited 
number of attempts. The game has three difficulty levels — Easy, Normal, 
and Hard — each with a different number range and attempt limit. Players 
earn points for guessing correctly and lose points for wrong guesses.

**Bugs Found:**
1. Hard difficulty range was set to 1-50 making it easier than Normal
2. Hints were completely backwards telling you to go higher when you were 
   already too high and lower when you were too low
3. The secret number was converting to a string on even attempts making 
   it impossible to win on those turns
4. The New Game button wasnt resetting the score history or game status properly
5. The attempt counter was showing one less attempt than you actually had
6. Wrong guesses were giving +5 points on even attempts instead of deducting
7. get_range_for_difficulty was missing a fallback return causing the app to crash
8. The TypeError fallback hints were still swapped after the main fix
9. update_score was returning None on odd wrong guesses corrupting the score

**Fixes Applied:**
1. Changed Hard difficulty range from 1-50 to 1-200
2. Swapped the hint messages so Go LOWER and Go HIGHER point the right way
3. Removed the if/else block that was converting the secret to a string 
   and replaced it with one clean line
4. Fixed New Game to properly reset attempts score history and status
5. Added +1 to the attempt counter display so it shows the correct number
6. Removed the condition that gave points for wrong guesses so it always deducts 5
7. Added return 1, 100 as a safe fallback at the end of get_range_for_difficulty
8. Fixed the TypeError fallback hints to match the corrected main hints
9. Removed the odd/even condition from update_score so it always returns a value
10. Refactored all 4 logic functions from app.py into logic_utils.py
11. Fixed the info message to show the correct range using {low} and {high}

## 📸 Demo Walkthrough

1. Open the terminal in VS Code and run `streamlit run app.py` — the game 
   opens automatically in your browser at localhost:8501

2. The sidebar on the left shows the difficulty selector — choose Easy, 
   Normal or Hard and the range and attempt limit update automatically to 
   match your choice

3. The main screen shows how many attempts you have left and the number 
   range to guess from — type a number into the text box and click 
   Submit Guess

4. If your guess is wrong the game shows a hint telling you to go HIGHER 
   or LOWER in the correct direction and your score goes down by 5 points

5. Keep guessing using the hints to narrow it down — if you run out of 
   attempts the game shows a Game Over message revealing the secret number 
   and your final score

6. If you guess correctly the game shows balloons and a You Won message 
   with your final score — the fewer attempts you used the more points you earn

7. Click New Game at any time to reset everything and start fresh with a 
   brand new secret number

**Screenshot** *(optional)*: <!-- Insert a screenshot of your fixed, winning game here -->

## 🧪 Test Results

```
# Paste your pytest output here, e.g.:
# pytest tests/
# ========================= 18 passed in 0.08s =========================
test_logic_utils.py::test_easy_range PASSED                                                  [  5%]
test_logic_utils.py::test_normal_range PASSED                                                [ 11%]
test_logic_utils.py::test_hard_range PASSED                                                  [ 16%]
test_logic_utils.py::test_unknown_difficulty_fallback PASSED                                 [ 22%]
test_logic_utils.py::test_parse_valid_number PASSED                                          [ 27%]
test_logic_utils.py::test_parse_empty_string PASSED                                          [ 33%]
test_logic_utils.py::test_parse_none PASSED                                                  [ 38%]
test_logic_utils.py::test_parse_decimal PASSED                                               [ 44%]
test_logic_utils.py::test_parse_letters PASSED                                               [ 50%]
test_logic_utils.py::test_check_guess_correct PASSED                                         [ 55%]
test_logic_utils.py::test_check_guess_too_high PASSED                                        [ 61%]
test_logic_utils.py::test_check_guess_too_low PASSED                                         [ 66%]
test_logic_utils.py::test_check_guess_hint_too_high PASSED                                   [ 72%]
test_logic_utils.py::test_check_guess_hint_too_low PASSED                                    [ 77%]
test_logic_utils.py::test_score_win PASSED                                                   [ 83%]
test_logic_utils.py::test_score_too_high_deducts PASSED                                      [ 88%]
test_logic_utils.py::test_score_too_low_deducts PASSED                                       [ 94%]
test_logic_utils.py::test_score_minimum_points_on_win PASSED                                 [100%]
```

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, describe the Enhanced UI changes here — a screenshot is optional]
