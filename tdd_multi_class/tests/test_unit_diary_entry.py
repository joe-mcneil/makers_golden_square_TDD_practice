from tdd_multi_class.lib.diary_entry import *
import pytest

# These are the same tests we had for DiaryEntry in the single class exercises.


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