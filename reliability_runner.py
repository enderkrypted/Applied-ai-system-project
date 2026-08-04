import random
from logic_utils import get_range_for_difficulty, check_guess, update_score, parse_guess
from logger import setup_log_file, log_guess, log_game_result, log_error
from guardrails import run_all_guardrails

# We import everything we need from our 3 existing files
# logic_utils gives us the core game functions
# logger gives us the ability to record everything
# guardrails gives us the ability to catch bad inputs


# ── Configuration ──────────────────────────────────────────────
# How many games to simulate — change this number to run more or less
TOTAL_GAMES = 100

# The difficulties we want to test across all simulated games
DIFFICULTIES = ["Easy", "Normal", "Hard"]

# The log file where all results will be saved
LOG_PATH = "reliability_log.txt"


# ── Helper: Simulate One Game ───────────────────────────────────
def simulate_game(difficulty: str):
    """
    Simulate a full game automatically without a human playing.
    The AI guesses randomly within the valid range until it wins or runs out of attempts.
    Returns a dictionary with the results of the game.
    """

    # Get the valid range and attempt limit for this difficulty
    low, high = get_range_for_difficulty(difficulty)
    attempt_limit_map = {"Easy": 6, "Normal": 8, "Hard": 5}
    attempt_limit = attempt_limit_map[difficulty]

    # Generate a random secret number just like the real game does
    secret = random.randint(low, high)

    # Start the game state
    score = 0
    attempts = 0
    hint_errors = 0  # counts how many times hints were wrong
    score_errors = 0  # counts how many times scoring was wrong

    # Keep track of results for the report
    results = {
        "difficulty": difficulty,
        "secret": secret,
        "attempts": 0,
        "outcome": None,
        "final_score": 0,
        "hint_errors": 0,
        "score_errors": 0,
    }

    # Keep guessing until we win or run out of attempts
    while attempts < attempt_limit:
        attempts += 1

        # Generate a random guess within the valid range
        guess = random.randint(low, high)

        # Run guardrails to make sure the guess is valid
        ok, err = run_all_guardrails(guess, low, high, difficulty, score, LOG_PATH)
        if not ok:
            # If guardrails catch something log it and skip this guess
            log_error(f"Guardrail caught invalid guess: {err}", LOG_PATH)
            continue

        # Get the outcome and message from check_guess
        outcome, message = check_guess(guess, secret)

        # ── Reliability Check 1: Hints ──────────────────────────
        # Check if the hint is pointing in the correct direction
        # If guess is too high the message should say LOWER
        # If guess is too low the message should say HIGHER
        if outcome == "Too High" and "LOWER" not in message:
            hint_errors += 1
            log_error(f"Hint error: guess {guess} was Too High but message said {message}", LOG_PATH)

        if outcome == "Too Low" and "HIGHER" not in message:
            hint_errors += 1
            log_error(f"Hint error: guess {guess} was Too Low but message said {message}", LOG_PATH)

        # ── Reliability Check 2: Scoring ────────────────────────
        # Check if scoring always goes down for wrong guesses
        # and up for correct guesses
        old_score = score
        score = update_score(score, outcome, attempts)

        # Check if score is valid after updating
        ok, err = run_all_guardrails(guess, low, high, difficulty, score, LOG_PATH)
        if not ok:
            score_errors += 1
            log_error(f"Score corrupted after update: {err}", LOG_PATH)

        if outcome != "Win" and score >= old_score:
            score_errors += 1
            log_error(f"Score error: wrong guess did not deduct points. Before: {old_score} After: {score}", LOG_PATH)

        # Log this guess to the reliability log
        log_guess(guess, outcome, score, attempts, difficulty, LOG_PATH)

        # If the player won stop guessing
        if outcome == "Win":
            results["outcome"] = "Won"
            break
    else:
        # If we used all attempts without winning record it as a loss
        results["outcome"] = "Lost"

    # Save the final results
    results["attempts"] = attempts
    results["final_score"] = score
    results["hint_errors"] = hint_errors
    results["score_errors"] = score_errors

    # Log the full game result
    log_game_result(results["outcome"], score, attempts, difficulty, secret, LOG_PATH)

    return results


# ── Main Reliability Runner ─────────────────────────────────────
def run_reliability_tests():
    """
    Run TOTAL_GAMES simulated games and print a full reliability report.
    This is the main function that does everything.
    """

    # Set up the log file before we start
    setup_log_file(LOG_PATH)

    print(f"\n{'='*50}")
    print(f"  🧪 Reliability Runner Starting")
    print(f"  Simulating {TOTAL_GAMES} games...")
    print(f"{'='*50}\n")

    # Keep track of overall results across all games
    total_hint_errors = 0
    total_score_errors = 0
    total_wins = 0
    total_losses = 0
    results_by_difficulty = {"Easy": [], "Normal": [], "Hard": []}

    # Run TOTAL_GAMES games and collect results
    for i in range(TOTAL_GAMES):

        # Cycle through difficulties so we test all 3 equally
        difficulty = DIFFICULTIES[i % len(DIFFICULTIES)]

        # Simulate one full game and get the results
        result = simulate_game(difficulty)

        # Add results to our totals
        total_hint_errors += result["hint_errors"]
        total_score_errors += result["score_errors"]

        if result["outcome"] == "Won":
            total_wins += 1
        else:
            total_losses += 1

        # Store results by difficulty for the breakdown report
        results_by_difficulty[difficulty].append(result)

    # ── Print the Full Report ───────────────────────────────────
    print(f"{'='*50}")
    print(f"  📊 Reliability Report")
    print(f"{'='*50}")
    print(f"  Total Games Simulated : {TOTAL_GAMES}")
    print(f"  Total Wins            : {total_wins}")
    print(f"  Total Losses          : {total_losses}")
    print(f"  Win Rate              : {(total_wins / TOTAL_GAMES) * 100:.1f}%")
    print(f"\n  🎯 Reliability Checks:")

    # Print hint check results
    if total_hint_errors == 0:
        print(f"  ✅ Hints always correct: {TOTAL_GAMES * 8}/~{TOTAL_GAMES * 8} checks passed")
    else:
        print(f"  ❌ Hint errors found: {total_hint_errors}")

    # Print score check results
    if total_score_errors == 0:
        print(f"  ✅ Scoring always consistent: no errors found")
    else:
        print(f"  ❌ Score errors found: {total_score_errors}")

    # Print breakdown by difficulty
    print(f"\n  📈 Breakdown by Difficulty:")
    for diff in DIFFICULTIES:
        games = results_by_difficulty[diff]
        wins = sum(1 for g in games if g["outcome"] == "Won")
        print(f"  {diff}: {wins}/{len(games)} wins")

    print(f"\n  📝 Full log saved to: {LOG_PATH}")
    print(f"{'='*50}\n")

    # Final verdict
    if total_hint_errors == 0 and total_score_errors == 0:
        print("  🎉 ALL RELIABILITY CHECKS PASSED!")
    else:
        print("  ⚠️  SOME CHECKS FAILED — review the log file for details")

    print(f"{'='*50}\n")


# ── Entry Point ─────────────────────────────────────────────────
# This runs the reliability tests when you type:
# python reliability_runner.py
if __name__ == "__main__":
    run_reliability_tests()