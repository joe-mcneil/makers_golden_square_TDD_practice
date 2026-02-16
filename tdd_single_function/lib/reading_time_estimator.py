def reading_time_estimator(file_path):
    if type(file_path) == str:
        with open(file_path, 'r') as file:
            text = file.read()
        word_count = len(text.split())
        return f"Reading this will take {word_count/200} minutes."
    else:
        raise Exception("This is not a valid text file path.")

