from tdd_single_function.lib.reading_time_estimator import *
import pytest

def test_estimator_returns_time_for_ten_words():
    file_path = r"C:\Users\joerm\Projects\Makers\golden_square_TDD_practice\tdd_single_function\lib\reading_time_estimator_sample_texts\ten_words.txt"
    actual = reading_time_estimator(file_path)
    expected = "Reading this will take 0.05 minutes."

    assert actual == expected


def test_estimator_returns_time_for_five_hundred_words():
    file_path = r"C:\Users\joerm\Projects\Makers\golden_square_TDD_practice\tdd_single_function\lib\reading_time_estimator_sample_texts\five_hundred_words.txt"
    actual = reading_time_estimator(file_path)
    expected = "Reading this will take 2.5 minutes."

    assert actual == expected


def test_estimator_returns_time_for_empty_text():
    file_path = r"C:\Users\joerm\Projects\Makers\golden_square_TDD_practice\tdd_single_function\lib\reading_time_estimator_sample_texts\empty.txt"
    actual = reading_time_estimator(file_path)
    expected = "Reading this will take 0.0 minutes."

    assert actual == expected

def test_estimator_returns_error_for_int():
    with pytest.raises(Exception) as e:
        reading_time_estimator(12)
    actual = str(e.value)
    expected = "This is not a valid text file path."

    assert actual == expected

def test_estimator_returns_error_for_none():
    with pytest.raises(Exception) as e:
        reading_time_estimator(12)
    actual = str(e.value)
    expected = "This is not a valid text file path."

    assert actual == expected