from logger import log_error

# We import log_error from logger.py so that every time a bad input
# is caught we automatically record it to the log file


def validate_guess_range(guess: int, low: int, high: int, log_path: str = "game_log.txt"):
    """
    Check if the guess is within the valid range for the current difficulty.
    Returns (ok: bool, error_message: str | None)
    """

    # Check if the guess is a negative number
    # Negative numbers should never be valid in this game
    if guess < 0:
        error_message = f"Guardrail triggered: Negative number entered ({guess})"
        log_error(error_message, log_path)
        return False, "❌ Negative numbers are not allowed. Try again."

    # Check if the guess is below the valid range for this difficulty
    # For example on Easy mode the range is 1-20 so 0 would be invalid
    if guess < low:
        error_message = f"Guardrail triggered: Guess {guess} is below minimum {low}"
        log_error(error_message, log_path)
        return False, f"❌ Your guess is too small. The range is {low} to {high}."

    # Check if the guess is above the valid range for this difficulty
    # For example on Easy mode the range is 1-20 so 500 would be invalid
    if guess > high:
        error_message = f"Guardrail triggered: Guess {guess} is above maximum {high}"
        log_error(error_message, log_path)
        return False, f"❌ Your guess is too large. The range is {low} to {high}."

    # If we get here the guess passed all checks and is valid
    return True, None


def validate_difficulty(difficulty: str, log_path: str = "game_log.txt"):
    """
    Check if the difficulty is one of the three valid options.
    Returns (ok: bool, error_message: str | None)
    """

    # List of the only valid difficulty options the game accepts
    valid_difficulties = ["Easy", "Normal", "Hard"]

    # If the difficulty passed in is not one of the valid ones record it and reject it
    if difficulty not in valid_difficulties:
        error_message = f"Guardrail triggered: Invalid difficulty entered ({difficulty})"
        log_error(error_message, log_path)
        return False, f"❌ Invalid difficulty. Choose from Easy, Normal or Hard."

    # If we get here the difficulty is valid
    return True, None


def validate_score(score: int, log_path: str = "game_log.txt"):
    """
    Check if the score is a valid integer and not corrupted.
    Returns (ok: bool, error_message: str | None)
    """

    # Check if the score is actually a number and not None or a string
    # This catches the bug we fixed earlier where update_score was returning None
    if not isinstance(score, int):
        error_message = f"Guardrail triggered: Score is corrupted ({score})"
        log_error(error_message, log_path)
        return False, "❌ Score is corrupted. Something went wrong with scoring."

    # If we get here the score is valid
    return True, None


def run_all_guardrails(guess: int, low: int, high: int, difficulty: str, score: int, log_path: str = "game_log.txt"):
    """
    Run all guardrail checks at once and return the first error found.
    Returns (ok: bool, error_message: str | None)
    """

    # First check if the difficulty is valid
    ok, err = validate_difficulty(difficulty, log_path)
    if not ok:
        return False, err

    # Then check if the guess is within the valid range
    ok, err = validate_guess_range(guess, low, high, log_path)
    if not ok:
        return False, err

    # Finally check if the score is valid and not corrupted
    ok, err = validate_score(score, log_path)
    if not ok:
        return False, err

    # If all checks pass return True with no error message
    return True, None