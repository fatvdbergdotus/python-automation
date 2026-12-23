
import dictionary
import random

# python -m pip install reportlab

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


class PaardesprongPuzzles:

    def __init__(
        self,
        word_length=8,
        number_of_puzzles=1,
        puzzles_per_line=1
    ):
        self.word_length = word_length

        self.words = dictionary.pick_words(
            dictionary.load_wordlist(word_length=word_length),
            number_of_words=number_of_puzzles
        )

        self.puzzles = [
            PaardesprongPuzzle(word)
            for word in self.words
        ]

        self.number_of_puzzles = len(self.puzzles)
        self.puzzles_per_line = puzzles_per_line

    def print_puzzles(self):
        puzzle_number = 0

        for start in range(
            0,
            self.number_of_puzzles,
            self.puzzles_per_line
        ):
            for line in range(3):

                for i in range(
                    start,
                    min(
                        start + self.puzzles_per_line,
                        self.number_of_puzzles
                    )
                ):

                    if line == 0:
                        print(
                            puzzle_number,
                            end="    " + " " * (
                                len(str(self.number_of_puzzles))
                                - len(str(puzzle_number))
                            )
                        )
                        puzzle_number += 1

                    else:
                        print(
                            " " * len(str(puzzle_number - 1)),
                            end="    " + " " * (
                                len(str(self.number_of_puzzles))
                                - len(str(puzzle_number - 1))
                            )
                        )

                    self.puzzles[i].print_distributed(line)

                print()

            print()

    def print_answer_keys(self):
        for puzzle_number, puzzle in enumerate(self.puzzles):
            print(f"Puzzle {puzzle_number}: {puzzle.word_text}")

        print()

    def print_puzzles_to_pdf(
        self,
        filename="paardesprong_puzzles.pdf",
        include_answer_key=True
    ):
        """
        Generate a PDF containing one puzzle per A4 page.

        Optionally adds an answer key after all puzzles.
        """

        doc = SimpleDocTemplate(
            filename,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=60,
            bottomMargin=60
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "PuzzleTitle",
            parent=styles["Title"],
            fontSize=24,
            leading=30,
            alignment=TA_CENTER,
            spaceAfter=30
        )

        number_style = ParagraphStyle(
            "PuzzleNumber",
            parent=styles["Heading2"],
            fontSize=16,
            alignment=TA_CENTER
        )

        answer_style = ParagraphStyle(
            "AnswerLine",
            parent=styles["Normal"],
            fontSize=18,
            alignment=TA_CENTER
        )

        story = []

        for puzzle_number, puzzle in enumerate(self.puzzles):

            # Puzzle title
            story.append(
                Paragraph(
                    f"Paardesprong Puzzle {puzzle_number + 1}",
                    title_style
                )
            )

            story.append(Spacer(1, 40))

            # Retrieve the 3x3 letter grid
            grid_data = [
                [
                    letter if letter is not None else ""
                    for letter in row
                ]
                for row in puzzle.grid
            ]

            # Create the puzzle table
            grid = Table(
                grid_data,
                colWidths=[100, 100, 100],
                rowHeights=[100, 100, 100]
            )

            grid.setStyle(
                TableStyle([
                    (
                        "GRID",
                        (0, 0),
                        (-1, -1),
                        2,
                        colors.black
                    ),
                    (
                        "ALIGN",
                        (0, 0),
                        (-1, -1),
                        "CENTER"
                    ),
                    (
                        "VALIGN",
                        (0, 0),
                        (-1, -1),
                        "MIDDLE"
                    ),
                    (
                        "FONTNAME",
                        (0, 0),
                        (-1, -1),
                        "Helvetica-Bold"
                    ),
                    (
                        "FONTSIZE",
                        (0, 0),
                        (-1, -1),
                        36
                    )
                ])
            )

            story.append(grid)

            story.append(Spacer(1, 70))

            # Answer area
            story.append(
                Paragraph("Solution:", number_style)
            )

            story.append(Spacer(1, 30))

            story.append(
                Paragraph(
                    "_" * 40,
                    answer_style
                )
            )

            # Each puzzle starts on a new page
            if puzzle_number < len(self.puzzles) - 1:
                story.append(PageBreak())

        # Add answer key at the end
        if include_answer_key:

            story.append(PageBreak())

            story.append(
                Paragraph(
                    "Answer Key",
                    title_style
                )
            )

            story.append(Spacer(1, 20))

            for puzzle_number, puzzle in enumerate(self.puzzles):

                story.append(
                    Paragraph(
                        f"Puzzle {puzzle_number + 1}: "
                        f"<b>{puzzle.word_text}</b>",
                        styles["Normal"]
                    )
                )

                story.append(Spacer(1, 10))

        # Generate PDF
        doc.build(story)

        print(
            f"PDF successfully generated: {filename}"
        )


class PaardesprongPuzzle:

    def __init__(self, word_text):

        if len(word_text) != 8:
            raise ValueError(
                "Paardesprong puzzles require exactly 8 letters."
            )

        self.word_text = word_text

        self.grid = [
            [None for _ in range(3)]
            for _ in range(3)
        ]

        self.distribute_letters()

    def distribute_letters(self):

        reverse = random.choice([True, False])

        begin = random.randint(
            0,
            len(self.word_text) - 1
        )

        distributed = [None] * len(self.word_text)

        for i, letter in enumerate(self.word_text):

            if reverse:
                distributed[
                    (begin - i) % len(self.word_text)
                ] = letter

            else:
                distributed[
                    (begin + i) % len(self.word_text)
                ] = letter

        # Chess knight's move distribution
        positions = [
            (0, 0),
            (1, 2),
            (2, 0),
            (0, 1),
            (2, 2),
            (1, 0),
            (0, 2),
            (2, 1)
        ]

        for letter, (row, column) in zip(
            distributed,
            positions
        ):
            self.grid[row][column] = letter

    def print_distributed(self, line_number):

        if 0 <= line_number < 3:

            print(
                " ".join(
                    letter if letter is not None else " "
                    for letter in self.grid[line_number]
                ),
                end="    "
            )

        else:
            raise ValueError(
                "line_number must be between 0 and 2 inclusive."
            )


if __name__ == "__main__":

    puzzles = PaardesprongPuzzles(
        word_length=8,
        number_of_puzzles=64,
        puzzles_per_line=1
    )

    # Print puzzles in console
    puzzles.print_puzzles()

    print("\n" * 10)

    # Print answer keys in console
    puzzles.print_answer_keys()

    # Generate PDF
    puzzles.print_puzzles_to_pdf(
        filename="paardesprong_puzzles.pdf",
        include_answer_key=False
    )
