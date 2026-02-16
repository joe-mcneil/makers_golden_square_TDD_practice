################################################ Diary Entry ##########################################################

class DiaryEntry:
    def __init__(self, title, contents):
        self.title = title
        self.contents = contents
        self.chunk_counter = 0

    def format(self):
        # Returns:
        #   A formatted diary entry, for example:
        #   "My Title: These are the contents"
        return f"{self.title}: {self.contents}"

    def count_words(self):
        # Returns:
        #   int: the number of words in the diary entry
        entry = self.format()
        word_count = len(entry.split())
        return word_count

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        # Returns:
        #   int: an estimate of the reading time in minutes for the contents at
        #        the given wpm.
        word_count = self.count_words()
        return word_count/wpm

    def reading_chunk(self, wpm, minutes):
        # Parameters
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   string: a chunk of the contents that the user could read in the
        #           given number of minutes
        #
        # If called again, `reading_chunk` should return the next chunk,
        # skipping what has already been read, until the contents is fully read.
        # The next call after that should restart from the beginning.
        entry_list = (self.format()).split()
        chunk_length = wpm * minutes
        chunklist = []
        for i in range((0 + (int(chunk_length) * self.chunk_counter)), (int(chunk_length) + (int(chunk_length) * self.chunk_counter))):
            chunklist.append(entry_list[i])
        chunk = " ".join(chunklist)
        self.chunk_counter += 1
        return chunk


################################################ Grammar Stats ########################################################


class GrammarStats:
    def __init__(self):
        self.counter = {"good": 0, "bad": 0}

    def check(self, text=None):
        # Parameters:
        #   text: string
        # Returns:
        #   bool: true if the text begins with a capital letter and ends with a
        #         sentence-ending punctuation mark, false otherwise
        correct_ending_punc = ".!?"
        if type(text) == str:
            if text[0].isupper() and text[-1] in correct_ending_punc:
                self.counter["good"] += 1
                return True
            else:
                self.counter["bad"] += 1
                return False
        else:
            raise Exception("Invalid input. Please enter a text string.")

    def percentage_good(self):
        # Returns:
        #   int: the percentage of texts checked so far that passed the check
        #        defined in the `check` method. The number 55 represents 55%.
        print(self.counter)

        raw_percentage = ((self.counter["good"] / (self.counter["good"] + self.counter["bad"])) * 100)
        return int(round(raw_percentage))
