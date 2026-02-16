def text_endpoint_verifier(text=None):
    correct_ending_punc = ".!?"
    if type(text) == str:
        if text[0].isupper() and text[-1] in correct_ending_punc:
            return "This text begins with a capital and ends with correct punctuation."
        elif  text[0].isupper():
            return "This text does not end with a correct punctuation mark."
        elif text[-1] in correct_ending_punc:
            return "This text does not start with a capital."
        else:
            return "This text does not begin with a capital or end with a correct punctuation mark."
    else:
        raise Exception("Invalid input. Please enter a text string.")