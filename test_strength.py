"""Tests for strength.analyze. Run with: pytest -v

Author: Aun Haider Niazi (FUSST)
"""

from strength import analyze


def test_empty_string_score_zero():
    assert analyze("")["score"] == 0


def test_password_common_score_zero():
    r = analyze("password")
    assert r["common"] is True
    assert r["score"] == 0


def test_leetspeak_variant_is_caught():
    r = analyze("P@ssw0rd")
    assert r["common"] is True
    assert r["score"] == 0


def test_strong_passphrase_scores_four():
    assert analyze("correct-horse-battery-staple-99!")["score"] == 4


def test_short_lowercase_scores_zero_or_one():
    assert analyze("abcdef")["score"] in (0, 1)


def test_repeats_cap_score_at_two():
    r = analyze("Zq7!aaaRt9#Lm2$")
    assert r["repeats"] is True
    assert r["score"] <= 2


def test_sequence_cap_score_at_two():
    r = analyze("Zq7!xyzRt9#Lm2$")
    assert r["sequence"] is True
    assert r["score"] <= 2


def test_sequence_detects_descending():
    assert analyze("Qw987!Zx")["sequence"] is True


def test_no_false_pattern_on_random_text():
    r = analyze("Kd8#mP2v")
    assert r["repeats"] is False and r["sequence"] is False


def test_score_always_in_range():
    cases = ["", "a", "abc", "Password1", "P@ssw0rd!", "aaaaaaaaaaaaaaaa",
             "correct-horse-battery-staple-99!", "Zz!!zz!!zz!!zz!!"]
    for c in cases:
        assert 0 <= analyze(c)["score"] <= 4
