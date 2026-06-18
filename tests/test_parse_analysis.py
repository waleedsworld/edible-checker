"""Unit tests for the model-reply parser."""
import app as app_module

parse_analysis = app_module.parse_analysis


def test_yes_is_edible():
    result = parse_analysis("EDIBLE: Yes\nDESCRIPTION: A ripe banana.")
    assert result["is_edible"] is True
    assert result["verdict"] == "Yay! 🎉"
    assert result["description"] == "A ripe banana."


def test_no_is_not_edible():
    result = parse_analysis("EDIBLE: No\nDESCRIPTION: A rubber duck.")
    assert result["is_edible"] is False
    assert result["verdict"] == "Nay! ❌"
    assert result["description"] == "A rubber duck."


def test_yes_inside_description_does_not_flip_verdict():
    # "yes" appears only after the DESCRIPTION marker, so the verdict is No.
    reply = "EDIBLE: No\nDESCRIPTION: You might say yes to a candle, but don't."
    result = parse_analysis(reply)
    assert result["is_edible"] is False


def test_case_insensitive_verdict():
    assert parse_analysis("edible: yes\ndescription: x")["is_edible"] is True
    assert parse_analysis("EDIBLE: YES\nDESCRIPTION: x")["is_edible"] is True


def test_missing_description_marker_falls_back_to_full_text():
    reply = "It is definitely a Yes for this fresh tomato."
    result = parse_analysis(reply)
    assert result["is_edible"] is True
    assert result["description"] == reply


def test_description_is_stripped():
    result = parse_analysis("EDIBLE: No\nDESCRIPTION:   spaced out   ")
    assert result["description"] == "spaced out"
