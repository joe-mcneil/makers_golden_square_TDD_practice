# Endpoint Verifier Function Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_As a user
So that I can improve my grammar
I want to verify that a text starts with a capital letter and ends with a suitable sentence-ending punctuation mark._

## 2. Design the Function Signature

```python
# EXAMPLE

def text_endpoint_verifier(text):
    """Checks whether a text starts with a capital and ends with a suitable sentence-ending punctuation mark.

    Parameters: (list all parameters and their types)
        text: A string representing a sentence or sentences.

    Returns: (state the return value and its type)
        A string that indicates the text is valid if:
         1) the text starts with a capital
         2) the text ends with a suitable punctuation mark for ending a sentence
        if only one, neither, or if something incorrect has been passed in:
         then return a suitable error message

    Side effects: (state any side effects)
        This function doesn't print anything or have any other side-effects
    """
    pass
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
Given a string with no correct endpoints
It returns a string saying so
"""
endpoint_verifier("Hello world") 
=> ["This text does not begin with a capital or end with a correct punctuation mark."]

"""
Given a string not starting with a capital
It returns a string saying so
"""
endpoint_verifier("hello world.") => ["This text does not start with a capital."]

"""
Given a string with no correct ending punctuation
It returns a string saying so
"""
endpoint_verifier("Hello world") 
=> ["This text does not end with a correct punctuation mark."]

"""
Given a string with both proper endpoints
It returns a string saying that it is correct
"""
endpoint_verifier("Hello world.") 
=> ["This text begins with a capital and ends with correct punctuation."]

"""
Given an input of any type other than string
It throws an error
"""
endpoint_verifier(None) throws an error

endpoint_verifier(2.5) throws an error

endpoint_verifier(True) throws an error
"""
Given no input
It throws an error
"""
endpoint_verifier("hello WoRLD") throws an error
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Ensure all test function names are unique, otherwise pytest will ignore them!
