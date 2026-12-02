# Advent of Code 2026 Day 2, https://adventofcode.com/2026/day/2
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day02.py
# This is the original solution
from collections import Counter

from aocd.models import Puzzle

colors = "roygbv"
col_map = {c: i for i, c in enumerate(colors)}

# Solved in 0:19:44
def partA(input):
    current = 0
    total = 0
    for instruction in input:
        num = col_map[instruction]
        dist = ((num + 6 - current) % 6) or 6
        total += dist
        current = num
    return total


# Solved in 0:38:16
def partB(input):
    counts = Counter(input)
    total = 0
    current = 0
    for c in "rvbgyo":
        if c in counts:
            num = col_map[c]
            dist = ((num + 6 - current) % 6) or 6
            total += dist + 6 * (counts[c]-1)
            current = num

    return total


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=2)
    partA("obbvb")
    # for example in puzzle.examples:
    #     if example.answer_a:
    #         answer = partA(example.input_data)
    #         assert (
    #             str(answer) == example.answer_a
    #         ), f"Part A: Expected {example.answer_a}, got {answer}"

    if puzzle.answered_a:
        answer = partA(puzzle.input_data)
        assert (
            str(answer) == puzzle.answer_a
        ), f"Part A: Expected {puzzle.answer_a}, got {answer}"
    else:
        puzzle.answer_a = partA(puzzle.input_data)
        assert puzzle.answered_a, "Answer A not correct"

    partB("roygbvroygbvroygbv")
    # for example in puzzle.examples:
    #     if example.answer_b:
    #         answer = partB(example.input_data)
    #         assert (
    #             str(answer) == example.answer_b
    #         ), f"Part B: Expected {example.answer_b}, got {answer}"

    if puzzle.answered_b:
        answer = partB(puzzle.input_data)
        assert (
            str(answer) == puzzle.answer_b
        ), f"Part B: Expected {puzzle.answer_b}, got {answer}"
    else:
        puzzle.answer_b = partB(puzzle.input_data)
        assert puzzle.answered_b, "Answer B not correct"
