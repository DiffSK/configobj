from configobj import ConfigObj, ParseError


def test_reads_triple_quoted_multiline_value_in_one_list_entry():
    expected = "line1\n line2\n line3"
    try:
        config = ConfigObj(['a="""' + expected + '"""'])
    except ParseError as error:
        raise AssertionError("triple-quoted value in one list entry should parse") from error

    assert config["a"] == expected
