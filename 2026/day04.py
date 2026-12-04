# Advent of Code 2026 Day 4, https://adventofcode.com/2026/day/4
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day04.py
# This is the cleaned solution

from itertools import batched, count, zip_longest

from aocd.models import Puzzle


def partA(input):
    total = 0
    for line in input.split():
        for l in range(1, len(line)+1):
            if max(len(set(("?", None, *k))) for k in zip_longest(*batched(line, l)))<4:
                total += l
                break
    return total


def partB(input):
    line = input.replace("\n", "")
    return next(l for l in count(1) if all(len(set(line[i::l]) - {"?"}) < 2 for i in range(l)))
    


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=4)

    puzzle_input = puzzle.input_data

    answer_a = partA(puzzle_input)
    answer_b = partB(puzzle_input)

    print(f"Answer A: {answer_a}, Answer B: {answer_b}")
    