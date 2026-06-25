from logic_utils import get_range_for_difficulty, parse_guess, check_guess, update_score


# ---- get_range_for_difficulty tests ----

def test_easy_range():
    low, high = get_range_for_difficulty("Easy")
    assert low == 1 and high == 20

def test_normal_range():
    low, high = get_range_for_difficulty("Normal")
    assert low == 1 and high == 100

def test_hard_range():
    low, high = get_range_for_difficulty("Hard")
    assert low == 1 and high == 200

def test_unknown_difficulty_fallback():
    low, high = get_range_for_difficulty("Unknown")
    assert low == 1 and high == 100


# ---- parse_guess tests ----

def test_parse_valid_number():
    ok, value, err = parse_guess("42")
    assert ok == True and value == 42 and err is None

def test_parse_empty_string():
    ok, value, err = parse_guess("")
    assert ok == False and err == "Enter a guess."

def test_parse_none():
    ok, value, err = parse_guess(None)
    assert ok == False and err == "Enter a guess."

def test_parse_decimal():
    ok, value, err = parse_guess("12.0")
    assert ok == True and value == 12

def test_parse_letters():
    ok, value, err = parse_guess("abc")
    assert ok == False and err == "That is not a number."


# ---- check_guess tests ----

def test_check_guess_correct():
    outcome, message = check_guess(42, 42)
    assert outcome == "Win"

def test_check_guess_too_high():
    outcome, message = check_guess(80, 42)
    assert outcome == "Too High"

def test_check_guess_too_low():
    outcome, message = check_guess(10, 42)
    assert outcome == "Too Low"

def test_check_guess_hint_too_high():
    outcome, message = check_guess(80, 42)
    assert "LOWER" in message

def test_check_guess_hint_too_low():
    outcome, message = check_guess(10, 42)
    assert "HIGHER" in message


# ---- update_score tests ----

def test_score_win():
    score = update_score(0, "Win", 1)
    assert score > 0

def test_score_too_high_deducts():
    score = update_score(50, "Too High", 1)
    assert score == 45

def test_score_too_low_deducts():
    score = update_score(50, "Too Low", 1)
    assert score == 45

def test_score_minimum_points_on_win():
    score = update_score(0, "Win", 20)
    assert score == 10