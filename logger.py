import os
import datetime

# This tells Python we need the os module to work with files and folders
# and datetime so we can timestamp every log entry


def setup_log_file(log_path: str = "game_log.txt"):
    """Create the log file if it doesn't exist yet."""

    # Check if the log file already exists
    # If it doesn't, create it and write a header at the top
    if not os.path.exists(log_path):
        with open(log_path, "w") as f:
            f.write("=== Glitchy Guesser Game Log ===\n")
            f.write(f"Log started: {datetime.datetime.now()}\n")
            f.write("=" * 40 + "\n\n")

    # If it already exists we just leave it alone and keep adding to it
    return log_path


def log_guess(
    guess,
    outcome: str,
    score: int,
    attempt_number: int,
    difficulty: str,
    log_path: str = "game_log.txt",
):
    """Record a single guess and its result to the log file."""

    # Get the current time so we know exactly when this guess happened
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Build the line we want to write to the log file
    # It includes the time, difficulty, attempt number, guess, outcome and score
    log_entry = (
        f"[{timestamp}] "
        f"Difficulty: {difficulty} | "
        f"Attempt: {attempt_number} | "
        f"Guess: {guess} | "
        f"Outcome: {outcome} | "
        f"Score: {score}\n"
    )

    # Open the log file in append mode so we add to it instead of overwriting it
    # "a" means append — it keeps everything that was already there
    with open(log_path, "a") as f:
        f.write(log_entry)


def log_game_result(
    outcome: str,
    final_score: int,
    total_attempts: int,
    difficulty: str,
    secret: int,
    log_path: str = "game_log.txt",
):
    """Record the final result of a full game to the log file."""

    # Get the current time for the final result timestamp
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Build a summary block that shows how the full game ended
    # This makes it easy to scan the log and see game results at a glance
    result_block = (
        f"\n[{timestamp}] GAME OVER\n"
        f"  Difficulty:     {difficulty}\n"
        f"  Secret Number:  {secret}\n"
        f"  Total Attempts: {total_attempts}\n"
        f"  Final Outcome:  {outcome}\n"
        f"  Final Score:    {final_score}\n"
        f"  {'-' * 30}\n"
    )

    # Append the game summary to the log file
    with open(log_path, "a") as f:
        f.write(result_block)


def log_error(
    error_message: str,
    log_path: str = "game_log.txt",
):
    """Record any errors or bad inputs to the log file."""

    # Get the timestamp for when the error happened
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Write the error to the log so we can track what went wrong and when
    error_entry = f"[{timestamp}] ERROR: {error_message}\n"

    # Append the error to the log file
    with open(log_path, "a") as f:
        f.write(error_entry)