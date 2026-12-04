# Advent of Code 2026 Day 4, https://adventofcode.com/2026/day/4
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day04.py
# This is the original solution
import itertools

from aocd.models import Puzzle


# Solved in 4:00:24
def partA(input):

    total = 0
    for line in input.split():
        for length in range(1, len(line)+1):
            valid = True
            batches = list(itertools.batched(line, length))
            symbol = ["?"]*length
            for b in batches:
                for i, s in enumerate(b):
                    if s!="?":
                        if symbol[i]!=s and symbol[i]!="?":
                            valid = False
                            break
                        symbol[i] = s
            if valid:
                break
        total += length
    return total


# Solved in 4:05:03
def partB(input):
    line = input.replace("\n", "")
    for length in range(1, len(line)+1):
        valid = True
        batches = list(itertools.batched(line, length))
        symbol = ["?"]*length
        for b in batches:
            for i, s in enumerate(b):
                if s!="?":
                    if symbol[i]!=s and symbol[i]!="?":
                        valid = False
                        break
                    symbol[i] = s
        if valid:
            break
    return length


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=4)
    for example in puzzle.examples:
        if example.answer_a:
            answer = partA(example.input_data)
            assert (
                str(answer) == example.answer_a
            ), f"Part A: Expected {example.answer_a}, got {answer}"

    if puzzle.answered_a:
        answer = partA(puzzle.input_data)
        assert (
            str(answer) == puzzle.answer_a
        ), f"Part A: Expected {puzzle.answer_a}, got {answer}"
    else:
        puzzle.answer_a = partA(puzzle.input_data)
        assert puzzle.answered_a, "Answer A not correct"

    # for example in puzzle.examples:
    #     if example.answer_b:
    #         answer = partB(example.input_data)
    #         assert (
    #             str(answer) == example.answer_b
    #         ), f"Part B: Expected {example.answer_b}, got {answer}"

    print(partB("""rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""))
    # exit()

    if puzzle.answered_b:
        answer = partB(puzzle.input_data)
        assert (
            str(answer) == puzzle.answer_b
        ), f"Part B: Expected {puzzle.answer_b}, got {answer}"
    else:
        puzzle.answer_b = partB(puzzle.input_data)
        assert puzzle.answered_b, "Answer B not correct"
