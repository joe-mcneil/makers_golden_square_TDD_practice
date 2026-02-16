from tdd_multi_class.lib.diary_entry import *


class Diary:
    def __init__(self):
        self.entries = []

    def add(self, entry):
        # Parameters:
        #   entry: an instance of DiaryEntry
        # Returns:
        #   Nothing
        # Side-effects:
        #   Adds the entry to the entries list
        self.entries.append(entry)

    def all(self):
        # Returns:
        #   A list of instances of DiaryEntry
        return [entry.format() for entry in self.entries]

    def count_words(self):
        # Returns:
        #   An integer representing the number of words in all diary entries
        # HINT:
        #   This method should make use of the `count_words` method on DiaryEntry.
        count = 0
        for entry in self.entries:
            count += entry.count_words()
        return count

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        # Returns:
        #   An integer representing an estimate of the reading time in minutes
        #   if the user were to read all entries in the diary.
        words = self.count_words()
        return words/wpm

    def find_best_entry_for_reading_time(self, wpm, minutes):
        # Parameters:
        #   wpm:     an integer representing the number of words the user can
        #            read per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   An instance of DiaryEntry representing the entry that is closest to,
        #   but not over, the length that the user could read in the minutes
        #   they have available given their reading speed.

        entry_reading_times = {entry.title: entry.reading_time(wpm) for entry in self.entries}
        reading_time = wpm * minutes
        closest_entry_reading_time = min(entry_reading_times, key=lambda title: abs(entry_reading_times[title] - reading_time))

        return f"The best entry for reading time is {closest_entry_reading_time}."

diary = Diary()
entry_june_15 = DiaryEntry("June 15th", "It was sunny today.")
entry_june_16 = DiaryEntry("June 16th", "It was rainy today.")
diary.add(entry_june_15)
diary.add(entry_june_16)

print(diary.entries)

