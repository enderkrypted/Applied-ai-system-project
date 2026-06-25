# 💭 Reflection: Game Glitch Investigator

## 1. What was broken when you started?

When I first looked at the code the game was completely unplayable. The hints 
were telling you to go the wrong direction so if your guess was too high it 
would say go higher which made it impossible to win by following the hints. 
The scoring was also broken because on even numbered wrong guesses it was 
actually giving you points instead of taking them away. There were 9 bugs 
total across both files which I had no idea about until I started going 
through the code with AI.

**Bug Reproduction Log**

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|-------|-------------------|-----------------|------------------------|
| Guess 80 when secret is 42 | Should say Go LOWER | Said Go HIGHER sending you the wrong way | No error just wrong hint |
| Select Hard difficulty | Should be hardest range 1-200 | Range was 1-50 making it easier than Normal | No error just wrong range |
| Wrong guess on even attempt | Should deduct 5 points | Was adding +5 points to score | No error just wrong score |
| Run game with logic_utils.py not filled in | Game should load | Crashed immediately with NotImplementedError | NotImplementedError: Refactor this function from app.py into logic_utils.py |

---

## 2. How did you use AI as a teammate?

I used Claude and ChatGPT on this project. Claude was my main tool for 
finding and fixing the bugs — I made it analyze segments of the code and it went through 
the main issues and I identified all 9 bugs gradually which I then fixed one by one. ChatGPT 
was better at explaining what was wrong in a way that was easier to 
understand as a beginner.

One example of AI being correct was when Claude told me the secret number 
was converting to a string on even attempts which was breaking win detection. 
I verified this by looking at the if/else block in the code and seeing that 
one branch was wrapping the secret in str() which would make it impossible 
to match an integer guess.

One example where I had to be careful was when the logic_utils.py file still 
had some errors even after I thought I had fixed everything. 
The AI told me the file was correct but when I actually ran the game it crashed 
because the real file on my computer still had code causing errors in it. 
I had to manually open the file delete the wrong code and manually enter the correct code in.

---

## 3. Debugging and testing your fixes

I decided a bug was really fixed when I could look at the code and see the 
logic made sense and then run the game or the tests to confirm it worked. 
For most bugs I asked Claude to review the code after each fix to make sure 
nothing was still broken.

I ran pytest on my test_logic_utils.py file which had 18 tests covering all 
4 functions. It showed me that all the functions were returning the correct 
values after the fixes were applied. For example the test for check_guess 
confirmed that when your guess is too high it now correctly returns Too High 
with a Go LOWER message.

Claude helped me understand what to put in the test file and explained what 
each test was actually checking. Without that I wouldnt have known how to 
write tests or what to even test for.

---

## 4. What did you learn about Streamlit and state?

Streamlit reruns the entire script from top to bottom every single time you 
click a button or interact with anything on the page. This means if you store 
a variable normally it gets reset to a new value every time you click something. 
Session state is basically a way to save variables so they survive those reruns 
— think of it like a sticky note that stays on the page instead of getting 
erased every time. So for the secret number we use session state to generate 
it once and keep it the same for the whole game instead of getting a new random 
number every time you click Submit.

---

## 5. Looking ahead: your developer habits

One habit I want to keep using is going through code bug by bug instead of 
trying to fix everything at once. Breaking it down into small pieces made it 
way easier to understand what was wrong and confirm each fix actually worked 
before moving on to the next one.

Next time I would make sure to actually open and check the files on my computer 
after the AI gives me the fixed code instead of assuming they updated 
automatically. That cost me time when the game crashed because logic_utils.py 
still had the old placeholder code in it even though the AI had already shown 
me the correct version.

This project made me realize that AI generated code is not always correct or 
complete and you still need to actually read through it and test it yourself 
because bugs can slip through that look fine on the surface but break the game 
in ways that are hard to notice without running it.