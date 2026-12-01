# Advent of Code 2026 Day 1, https://adventofcode.com/2026/day/1
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day01.py
# This is the original solution
from collections import defaultdict

from aocd.models import Puzzle


def partA(input):
    counts = defaultdict(int)
    for line in input.splitlines():
        counts[line.strip()] += 1
    common = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    print(common)
    res = int(common[0][0]) * int(common[1][0]) * int(common[2][0])
    return res


def partB(input):
    counts = defaultdict(int)
    for line in input.splitlines():
        counts[line.strip()] += 1
    common = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    print(common)
    res = int(common[0][0]) * int(common[1][0]) * int(common[2][0])
    return res


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=1)

    puzzle_input = puzzle.input_data

    answer_a = partA(puzzle_input)
    answer_b = partB(puzzle_input)

    print(f"Answer A: {answer_a}, Answer B: {answer_b}")
    