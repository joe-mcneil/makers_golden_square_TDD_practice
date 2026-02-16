############################################## Factorial Debugging Demo ##############################################

## Original Code ##

# def factorial(n):
#     product = 1
#     while n > 0:
#         n -= 1
#         product *= n
#     return product



def factorial(n):
    product = 1
    while n >= 1:
        product *= n
        n -= 1
    return product

# print(factorial(5))
# Expected: 120 (the result of: 5 * 4 * 3 * 2 * 1)
# Actual: 0


############################################## Vowel Remover Debugging ##############################################

## Original Code ##
# class VowelRemover:
#     def __init__(self, text):
#         self.text = text
#         self.vowels = ["a", "e", "i", "o", "u"]

#     def remove_vowels(self):
#         i = 0
#         while i < len(self.text):
#             if self.text[i].lower() in self.vowels:
#                 self.text = self.text[:i] + self.text[i+1:]
#             i += 1
#         return self.text


class VowelRemover:
    def __init__(self, text):
        self.text = text
        self.vowels = ["a", "e", "i", "o", "u"]

    def remove_vowels(self):
        i = 0
        while i < len(self.text):
            if self.text[i].lower() in self.vowels:
                self.text = self.text[:i] + self.text[i+1:]
            else:
                i += 1
        return self.text

# Debugging
# remover = VowelRemover("aeiou")
# print(remover.remove_vowels())


############################################## Letter Counter Debugging ##############################################

## Original Code ##

# class LetterCounter:
#     def __init__(self, text):
#         self.text = text

#     def calculate_most_common(self):
#         counter = {}
#         most_common = None
#         most_common_count = 1
#         for char in self.text:
#             if not char.isalpha():
#                 continue
#             counter[char] = counter.get(char, 1) + 1
#             if counter[char] > most_common_count:
#                 most_common = char
#                 most_common_count += counter[char]
#         return [most_common_count, most_common]

class LetterCounter:
    def __init__(self, text):
        self.text = text

    def calculate_most_common(self):
        counter = {}
        most_common = None
        most_common_count = 0
        for char in self.text:
            if not char.isalpha():
                continue
            counter[char] = counter.get(char, 0) + 1
            if counter[char] > most_common_count:
                most_common = char
                most_common_count = counter[char]
        return [most_common_count, most_common]


counter = LetterCounter("Digital Punk")
print(counter.calculate_most_common())
# Intended output:
# [2, "i"]

counter_2 = counter = LetterCounter("The rain in Spain is mainly on the plain.")
print(counter_2.calculate_most_common())
# Intended output:
# [6, "i"]                             
# Note that this program can't handle two letters tied in freuqency - "n" also occurs 6 times.
# In ties it will always return the most common letter that occurs first.



