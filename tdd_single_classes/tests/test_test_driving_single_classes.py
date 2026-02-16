from tdd_single_classes.lib.test_driving_single_classes import *
import pytest

def test_diary_entry_formatting():
    entry = DiaryEntry("Tuesday May 16th", "Today was rainy and I failed once again to juggle six balls.")
    actual = entry.format()
    expected = "Tuesday May 16th: Today was rainy and I failed once again to juggle six balls."

    assert actual == expected

def test_diary_entry_count():
    entry = DiaryEntry("Tuesday May 16th", "Today was rainy and I failed once again to juggle six balls.")
    actual = entry.count_words()
    expected = 15

    assert actual == expected

def test_diary_entry_readinng_time():
    entry = DiaryEntry("Tuesday May 16th", "Today was rainy and I failed once again to juggle six balls.")
    actual = entry.reading_time(150)
    expected = 0.1

    assert actual == expected

def test_diary_entry_reading_chunk_one_chunk():
    title = "Word word word word word."
    contents = ""
    for i in range(1,99):
        contents += title
    entry = DiaryEntry(title, contents)

    actual = entry.reading_chunk(5, 1)
    expected = "Word word word word word.:"

    assert actual == expected

def test_diary_entry_reading_chunk_second_chunk():
    title = "Word word word word word."
    next_chunk_text = " Word word word word word!"
    contents = ""
    for i in range(1,99):
        contents += next_chunk_text
    entry = DiaryEntry(title, contents)

    entry.reading_chunk(5, 1)
    actual = entry.reading_chunk(5, 1)
    expected = "Word word word word word!"

    assert actual == expected

################################################# GrammarStats Checks #################################################

def test_grammar_check_returns_false():
    grammar = GrammarStats()
    actual = grammar.check("hello")
    expected = False

    assert actual == expected

def test_grammar_check_returns_true():
    grammar = GrammarStats()
    actual = grammar.check("Hello.")
    expected = True

    assert actual == expected

def test_grammar_check_handles_improper_input():
    grammar = GrammarStats()
    with pytest.raises(Exception) as e1:
        grammar.check()
    with pytest.raises(Exception) as e2:
        grammar.check(9)
    actual1 = str(e1.value)
    actual2 = str(e2.value)
    expected = "Invalid input. Please enter a text string."

    assert actual1 == expected
    assert actual2 == expected


def test_grammar_percentage_good_returns_fifty_fifty():
    grammar = GrammarStats()
    grammar.check("hello")
    grammar.check("Hello.")
    actual = grammar.percentage_good()
    expected = 50

    assert actual == expected

def test_grammar_percentage_good_returns_thirty_three():
    grammar = GrammarStats()
    grammar.check("hello")
    grammar.check("hello")
    grammar.check("Hello.")
    actual = grammar.percentage_good()
    expected = 33

    assert actual == expected

def test_grammar_percentage_good_returns_sixty_seven():     # Check proper rounding behaviour
    grammar = GrammarStats()
    grammar.check("hello")
    grammar.check("Hello.")
    grammar.check("Hello.")
    actual = grammar.percentage_good()
    expected = 67

    assert actual == expected