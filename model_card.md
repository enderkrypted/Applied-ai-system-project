🃏 Model Card — Glitchy Guesser Applied AI System
🔍 Limitations and Biases

The biggest limitation of this system is that the reliability runner guesses completely randomly within the valid range instead of using a smart strategy like binary search. This is why the win rate was only 16% across 100 simulated games even though the game logic itself was working perfectly. The system has no memory between games meaning it cannot learn from previous attempts and get better over time. Each game starts fresh with no knowledge of what worked before.

Another limitation is that the difficulty ranges are hardcoded. Easy is always 1-20, Normal is always 1-100, and Hard is always 1-200. There is no way for the player to customize the range or create their own difficulty level. The attempt limits are also fixed which means a player cannot adjust how many guesses they get.

The scoring system also has a bias toward punishing players equally for being too high or too low regardless of how close they were to the answer. A guess of 41 when the secret is 42 loses the same 5 points as a guess of 1 when the secret is 42 which is not a fair reflection of how close the player actually was.

⚠️ Misuse and Prevention

This is a simple number guessing game so the risk of serious misuse is low. However there are a few ways someone could try to abuse the system. A player could open the Developer Debug Info expander which shows the secret number directly on screen making it trivial to win every game without actually guessing. This was left in intentionally as a debugging tool but in a production version it should be removed or hidden behind a password.

Someone could also try to manipulate the score by entering invalid inputs repeatedly to see if they can corrupt the scoring system. The guardrails in guardrails.py prevent this by catching negative numbers, out of range guesses, and corrupted score values before they can reach the game logic. Every invalid input is also logged to game_log.txt so there is always a record of what was attempted.

To prevent further misuse in a future version the Developer Debug Info section should be completely removed from the production build and the log file should be monitored for repeated invalid inputs that could indicate someone is trying to break the game.

 What Surprised Me During Reliability Testing

The biggest surprise during reliability testing was how many things looked correct on the surface but were actually broken underneath. For example the hints looked like they were working when you played the game manually but the original code had them completely backwards so the only reason it seemed okay was because players were ignoring the hints and guessing randomly anyway.

Another surprise was how the secret number was converting to a string on every even attempt. This was completely invisible when playing normally because the TypeError fallback block was catching it silently and trying to handle it but getting the wrong answer. Without the reliability runner and unit tests this bug could have gone unnoticed for a long time.

The win rate of 16% also surprised me at first because I expected the random guesser to do better. But after thinking about it the math makes sense because on Hard difficulty the range is 1-200 with only 5 attempts which gives a very low probability of randomly hitting the right number in time.

Running 100 games also showed me that the system never crashed once even with completely random inputs across all three difficulty levels which proved the guardrails and error handling were working exactly as intended.

🤝 AI Collaboration

I used Claude as my main AI collaborator throughout this project. I pasted the original buggy code into Claude and asked it to act as a software engineer and find every bug and fix it. Claude identified all 9 bugs across both files and explained each one in simple terms so I could understand what was wrong before applying the fix.

One instance where the AI gave a helpful suggestion:

The most helpful suggestion Claude gave was identifying that the secret number was converting to a string on every even attempt. This was a subtle bug that was very hard to spot just by reading the code because the if/else block looked like it was doing something meaningful when in reality both branches were doing completely different things that broke win detection on alternate attempts. Claude caught this immediately and explained exactly why it was happening and how to fix it by collapsing the block into a single line.

One instance where the AI suggestion was flawed or incorrect:

The most notable flawed suggestion was when Claude told me the logic_utils.py file was correct and complete after showing me the fixed code. When I actually ran the game it immediately crashed with a NotImplementedError because the real file on my computer still had the old placeholder code in it. Claude had shown me the correct code but assumed the file had been updated when it had not. I had to manually open the file, select all the old content, delete it, paste the new code in and save it before the game would run. This taught me that AI can show you the right answer but you still have to verify the actual files on your computer are updated and not just assume they changed automatically.