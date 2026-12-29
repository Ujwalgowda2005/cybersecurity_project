from analyzer.password_checker import analyze_password


def test_common_password_is_weak():
    result = analyze_password("password")
    assert result["common"] is True
    assert result["strength"] == "Weak"


def test_longer_password_gets_more_credit_than_short_one():
    short = analyze_password("abc")
    longer = analyze_password("RiverStone!Cloud92")
    assert longer["score"] > short["score"]


def test_character_categories_are_detected():
    result = analyze_password("Hello@123")
    assert result["uppercase"] is True
    assert result["lowercase"] is True
    assert result["numbers"] is True
    assert result["special"] is True


def test_sequential_pattern_is_detected():
    assert analyze_password("abc12345")["sequential"] is True
