from analyzer.pattern_detector import detect_patterns


def test_sequence_is_reported():
    assert detect_patterns("abc12345")


def test_unremarkable_text_has_no_pattern():
    assert detect_patterns("MangoRiverCloud") == []
