## This is starts with a copy of the DiaryEntry class we made for the single class TDD exercises.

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