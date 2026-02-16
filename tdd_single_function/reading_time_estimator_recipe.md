# Reading Time Estimator Function Design Recipe

## 1. Describe the Problem

_As a user
So that I can manage my time
I want to see an estimate of reading time for a text, 
assuming that I can read 200 words a minute._

## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
def estimate_reading_time(file_path):
    
    # Parameters: 
    #     file_path: Path to a file containing the whole text to be estimated.
    # 
    # Returns: 
    #     An estimate of the reading time in minutes, returned as an f-string.
    # 
    # Side effects: 
    #     This function doesn't print anything or have any other side-effects
    # 
    pass 
```

## 3. Create Examples as Tests

```python
"""
Given a text of ten words
it returns the estimated reading time based on a speed of 200wpm.
"""
estimate_reading_time(ten_words.txt) => ["Reading this will take 0.05 minutes."]

"""
Given a text string of five hundred words
it returns the estimated reading time based on a speed of 200wpm.
"""
estimate_reading_time(five_hundred_words.txt) => ["Reading this will take 2.5 minutes."]

"""
Given an empty text
It returns an estimate of zero minutes
"""
estimate_reading_time("empty.txt") => "Reading this will take 0.0 minutes.

"""
Given an inproper input, i.e. an integer
It throws an error
"""
estimate_reading_time(12) => throws an error "This is not a valid text file path."

"""
Given an inproper input, i.e. None
It throws an error
"""
estimate_reading_time(None) => throws an error "This is not a valid text file path."
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.extract_uppercase import *

"""
Given a lower and an uppercase word
It returns a list with the uppercase word
"""
def test_extract_uppercase_with_upper_then_lower():
    result = extract_uppercase("hello WORLD")
    assert result == ["WORLD"]
```

Ensure all test function names are unique, otherwise pytest will ignore them!
