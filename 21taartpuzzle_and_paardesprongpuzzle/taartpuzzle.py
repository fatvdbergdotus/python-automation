import dictionary

class TaartPuzzles:
    def __init__(self, number_of_words, words_per_line):
        self.puzzles = [TaartPuzzle(word) for word in dictionary.pick_words(dictionary.load_wordlist(word_length=9), number_of_words)]
        self.number_of_words = number_of_words
        self.words_per_line = words_per_line

    def print_puzzles(self):
        puzzle_number = 0
        for start in range(0, self.number_of_words, self.words_per_line):
            for line in range(9):
                for i in range(start, min(start + self.words_per_line, self.number_of_words)):
                    if line == 0:
                        print(f"{puzzle_number}", end="  ")
                        puzzle_number += 1
                    else:
                        print(" " * (len(f"{puzzle_number}")), end="  ")
                    self.puzzles[i].print_distributed(line)
                    print(" ", end="")
                print()
            print()
    
    def print_answer_keys(self):
        for puzzle_number, puzzle in enumerate(self.puzzles):
            print(f"Puzzle {puzzle_number}: {puzzle.word_text}")
        print()

class TaartPuzzle:
    def __init__(self, word_text):
        import random
        self.word_text = word_text
        self.question_mark_letter = random.randint(0, len(self.word_text) - 1)
        self.distribute_word = self.distribute_letters()
        

    def distribute_letters(self):
        import random
        reverse = random.choice([True, False])
        begin = random.randint(0, len(self.word_text) - 1)
        distributed = [" "] * len(self.word_text)
        for i in range(len(self.word_text)):
            index = (begin + i) % len(self.word_text)
            if reverse:
                index = (begin - i) % len(self.word_text)
            distributed[index] = self.word_text[i]
            if index == self.question_mark_letter:
                distributed[index] = "?"
        return distributed

    def print_distributed(self, line):
        if line < len(self.distribute_word):
            print(self.distribute_word[line], end="  ")
        else:
            print(" ", end="")

if __name__ == "__main__":
    puzzles = TaartPuzzles(number_of_words=64, words_per_line=8)
    puzzles.print_puzzles()
    print("\n"*10)
    puzzles.print_answer_keys()