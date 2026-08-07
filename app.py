import streamlit as st
from logic_utils import get_range_for_difficulty, parse_guess, check_guess, update_score
from guardrails import run_all_guardrails
from logger import setup_log_file, log_guess, log_game_result, log_error
import random

# Set up the log file when the app starts
setup_log_file()

st.set_page_config(page_title="Glitchy Guesser", page_icon="🎮")

st.title("🎮 Game Glitch Investigator")
st.caption("An AI-generated guessing game. Something is off.")

st.sidebar.header("Settings")

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Normal", "Hard"],
    index=1,
)

attempt_limit_map = {
    "Easy": 6,
    "Normal": 8,
    "Hard": 5,
}
attempt_limit = attempt_limit_map[difficulty]

low, high = get_range_for_difficulty(difficulty)

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")

# ── Session State ───────────────────────────────────────────────
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(low, high)

if "attempts" not in st.session_state:
    st.session_state.attempts = 1

if "score" not in st.session_state:
    st.session_state.score = 0

if "status" not in st.session_state:
    st.session_state.status = "playing"

if "history" not in st.session_state:
    st.session_state.history = []

if "history_outcomes" not in st.session_state:
    st.session_state.history_outcomes = []

# ── Score and Attempts Display ──────────────────────────────────
st.subheader("Make a guess")

col_info1, col_info2, col_info3 = st.columns(3)
with col_info1:
    st.metric("Score", st.session_state.score)
with col_info2:
    st.metric("Attempts Left", attempt_limit - st.session_state.attempts + 1)
with col_info3:
    st.metric("Difficulty", difficulty)

st.info(f"Guess a number between {low} and {high}.")

# ── Guess History Display ───────────────────────────────────────
if st.session_state.history:
    st.subheader("📜 Guess History")
    for i, (guess, outcome) in enumerate(zip(
        st.session_state.history,
        st.session_state.history_outcomes
    )):
        if outcome == "Win":
            st.success(f"Guess {i + 1}: {guess} — 🎉 Correct!")
        elif outcome == "Too High":
            st.error(f"Guess {i + 1}: {guess} — 📉 Too High")
        elif outcome == "Too Low":
            st.warning(f"Guess {i + 1}: {guess} — 📈 Too Low")
        else:
            st.error(f"Guess {i + 1}: {guess} — ❌ Invalid")

# ── Developer Debug Info ────────────────────────────────────────
with st.expander("Developer Debug Info"):
    st.write("Secret:", st.session_state.secret)
    st.write("Attempts:", st.session_state.attempts)
    st.write("Score:", st.session_state.score)
    st.write("Difficulty:", difficulty)
    st.write("History:", st.session_state.history)
    st.write("Outcomes:", st.session_state.history_outcomes)

# ── Input and Buttons ───────────────────────────────────────────
raw_guess = st.text_input(
    "Enter your guess:",
    key=f"guess_input_{difficulty}"
)

col1, col2, col3 = st.columns(3)
with col1:
    submit = st.button("Submit Guess 🚀")
with col2:
    new_game = st.button("New Game 🔁")
with col3:
    show_hint = st.checkbox("Show hint", value=True)

if new_game:
    st.session_state.attempts = 1
    st.session_state.score = 0
    st.session_state.history = []
    st.session_state.history_outcomes = []
    st.session_state.status = "playing"
    st.session_state.secret = random.randint(low, high)
    st.success("New game started.")
    st.rerun()

if st.session_state.status != "playing":
    if st.session_state.status == "won":
        st.success("You already won. Start a new game to play again.")
    else:
        st.error("Game over. Start a new game to try again.")
    st.stop()

# ── Submit Logic ────────────────────────────────────────────────
if submit:
    st.session_state.attempts += 1

    ok, guess_int, err = parse_guess(raw_guess)

    if not ok:
        log_error(f"Invalid input: {raw_guess}")
        st.session_state.history.append(raw_guess)
        st.session_state.history_outcomes.append("Invalid")
        st.error(err)
    else:
        guard_ok, guard_err = run_all_guardrails(
            guess_int, low, high, difficulty, st.session_state.score
        )

        if not guard_ok:
            st.session_state.history.append(guess_int)
            st.session_state.history_outcomes.append("Invalid")
            st.error(guard_err)
        else:
            st.session_state.history.append(guess_int)

            secret = st.session_state.secret
            outcome, message = check_guess(guess_int, secret)

            st.session_state.history_outcomes.append(outcome)

            if show_hint:
                st.warning(message)

            st.session_state.score = update_score(
                current_score=st.session_state.score,
                outcome=outcome,
                attempt_number=st.session_state.attempts,
            )

            log_guess(
                guess=guess_int,
                outcome=outcome,
                score=st.session_state.score,
                attempt_number=st.session_state.attempts,
                difficulty=difficulty,
            )

            if outcome == "Win":
                st.balloons()
                st.session_state.status = "won"
                log_game_result(
                    outcome="Won",
                    final_score=st.session_state.score,
                    total_attempts=st.session_state.attempts,
                    difficulty=difficulty,
                    secret=secret,
                )
                st.success(
                    f"You won! The secret was {st.session_state.secret}. "
                    f"Final score: {st.session_state.score}"
                )
            else:
                if st.session_state.attempts >= attempt_limit:
                    st.session_state.status = "lost"
                    log_game_result(
                        outcome="Lost",
                        final_score=st.session_state.score,
                        total_attempts=st.session_state.attempts,
                        difficulty=difficulty,
                        secret=secret,
                    )
                    st.error(
                        f"Out of attempts! "
                        f"The secret was {st.session_state.secret}. "
                        f"Score: {st.session_state.score}"
                    )

st.divider()
st.caption("Glitchy Guesser — Built by [Saeed Albachir]")