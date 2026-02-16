from tdd_single_function.lib.text_endpoint_verifier import *
import pytest

def test_verify_correct_endpoints():
    text = "Hello world."
    actual = text_endpoint_verifier(text)
    expected = "This text begins with a capital and ends with correct punctuation."
    assert actual == expected

def test_verify_begins_with_capital():
    text = "hello world."
    actual = text_endpoint_verifier(text)
    expected = "This text does not start with a capital."
    assert actual == expected

def test_verify_ends_with_correct_punctuation():
    text = "Hello world"
    actual = text_endpoint_verifier(text)
    expected = "This text does not end with a correct punctuation mark."
    assert actual == expected

def test_verify_no_correct_endpoints():
    text = "hello world"
    actual = text_endpoint_verifier(text)
    expected = "This text does not begin with a capital or end with a correct punctuation mark."
    assert actual == expected

def test_verify_incorrect_inputs():
    with pytest.raises(Exception) as e1:
        text_endpoint_verifier(None)
    with pytest.raises(Exception) as e2:
        text_endpoint_verifier(2.5)
    actual1 = str(e1.value)
    actual2 = str(e2.value)
    expected = "Invalid input. Please enter a text string."

    assert actual1 == expected
    assert actual2 == expected

def test_verify_no_input():
    with pytest.raises(Exception) as e:
        text_endpoint_verifier()
    actual = str(e.value)
    expected = "Invalid input. Please enter a text string."

    assert actual == expected


