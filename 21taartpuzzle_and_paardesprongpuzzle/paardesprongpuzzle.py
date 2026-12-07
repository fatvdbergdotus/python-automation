import dictionary

class PaardesprongPuzzles:
    def __init__(self, word_length=8, number_of_puzzles=1, puzzles_per_line=1):
        self.word_length = word_length
        self.words = dictionary.pick_words(dictionary.load_wordlist(word_length=word_length), number_of_words=number_of_puzzles)
        self.puzzles = [PaardesprongPuzzle(word) for word in self.words]
        self.number_of_puzzles = number_of_puzzles
        self.puzzles_per_line = puzzles_per_line

    def print_puzzles(self):
        puzzle_number = 0
        for start in range(0, self.number_of_puzzles, self.puzzles_per_line):
            for line in range(3):
                for i in range(start, min(start + self.puzzles_per_line, self.number_of_puzzles)):
                    if line == 0:
                        print(puzzle_number, end="    "+ " " * (len(str(self.number_of_puzzles)) - len(str(puzzle_number))))
                        puzzle_number += 1
                    else:
                        print(" " * len(str(puzzle_number - 1)), end="    " + " " * (len(str(self.number_of_puzzles)) - len(str(puzzle_number - 1))))
                    self.puzzles[i].print_distributed(line)
                print()
            print()

    def print_answer_keys(self):
        for puzzle_number, puzzle in enumerate(self.puzzles):
            print(f"Puzzle {puzzle_number}: {puzzle.word_text}")
        print()
            

class PaardesprongPuzzle:
    def __init__(self, word_text):
        self.word_text = word_text
        self.__three_by_three_array__ = [[None for _ in range(3)] for _ in range(3)]
        self.distribute_letters()

    def distribute_letters(self):
        import random
        reverse = random.choice([True, False])
        begin = random.randint(0, len(self.word_text) - 1)
        distributed = [None] * len(self.word_text)
        for i, letter in enumerate(self.word_text):
            if reverse:
                distributed[(begin - i) % len(self.word_text)] = letter
            else:
                distributed[(begin + i) % len(self.word_text)] = letter

        # implement a chess knight's move distribution for the letters
        self.__three_by_three_array__[0][0] = distributed[0]
        self.__three_by_three_array__[1][2] = distributed[1]
        self.__three_by_three_array__[2][0] = distributed[2]
        self.__three_by_three_array__[0][1] = distributed[3]
        self.__three_by_three_array__[2][2] = distributed[4]
        self.__three_by_three_array__[1][0] = distributed[5]
        self.__three_by_three_array__[0][2] = distributed[6]
        self.__three_by_three_array__[2][1] = distributed[7]

    def print_distributed(self, line_number):
        if 0 <= line_number < 3:
            print(" ".join(letter if letter is not None else " " for letter in self.__three_by_three_array__[line_number]), end="    ")
        else:
            raise ValueError("line_number must be between 0 and 2 inclusive.")

if __name__ == "__main__":
    puzzles = PaardesprongPuzzles(word_length=8, number_of_puzzles=64, puzzles_per_line=8)
    puzzles.print_puzzles()
    print("\n"*10)
    puzzles.print_answer_keys()