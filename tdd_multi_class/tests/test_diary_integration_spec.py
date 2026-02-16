from tdd_multi_class.lib.diary import *
from tdd_multi_class.lib.diary_entry import *

def test_diary_entries_integration():
    diary = Diary()
    entry = DiaryEntry("June 15th", "It was sunny today.")

def test_diary_entries_integration_add_entry():
    diary = Diary()
    entry = DiaryEntry("June 15th", "It was sunny today.")
    diary.add(entry)
    actual = diary.entries[0].format()
    expected = "June 15th: It was sunny today."

    assert actual == expected

def test_diary_entries_integration_add_entries_and_list_all():
    diary = Diary()
    entry_june_15 = DiaryEntry("June 15th", "It was sunny today.")
    entry_june_16 = DiaryEntry("June 16th", "It was rainy today.")
    diary.add(entry_june_15)
    diary.add(entry_june_16)
    actual = diary.all()
    expected = ["June 15th: It was sunny today.", "June 16th: It was rainy today."]

    assert actual == expected

def test_diary_entries_integration_add_entries_and_count_words():
    diary = Diary()
    entry_june_15 = DiaryEntry("June 15th", "It was sunny today.")
    entry_june_16 = DiaryEntry("June 16th", "It was rainy today.")
    diary.add(entry_june_15)
    diary.add(entry_june_16)
    actual = diary.count_words()
    expected = 12

    assert actual == expected

def test_diary_entries_integration_add_entries_and_calc_reading_time():
    diary = Diary()
    entry_june_15 = DiaryEntry("June 15th", "It was sunny today.")
    entry_june_16 = DiaryEntry("June 16th", "It was rainy today.")
    diary.add(entry_june_15)
    diary.add(entry_june_16)
    actual = diary.reading_time(250)
    expected = 12/250

    assert actual == expected

def test_diary_entries_integration_add_entries_and_find_best_entry():
    diary = Diary()
    entry_june_15 = DiaryEntry("June 15th", "It was sunny today.")
    title = "June 16th"
    contents = ""
    for i in range(1,99):
        contents += "Word word word."
    entry_june_16 = DiaryEntry(title, contents)
    diary.add(entry_june_15)
    diary.add(entry_june_16)
    actual = diary.find_best_entry_for_reading_time(250, 2)
    expected = "The best entry for reading time is June 16th."

    assert actual == expected