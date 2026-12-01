# Advent of Code 2026 Day 1, https://adventofcode.com/2026/day/1
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day01.py
# This is the cleaned solution
from collections import Counter
from math import prod

from aocd.models import Puzzle


def partA(input):
    return prod(int(v) for v,_ in Counter(input.splitlines()).most_common(3))


def partB(input):
    return prod(int(v) for v,_ in Counter(input.splitlines()).most_common()[::-1][:3])


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=1)

    puzzle_input = puzzle.input_data

    answer_a = partA(puzzle_input)
    answer_b = partB(puzzle_input)

    print(f"Answer A: {answer_a}, Answer B: {answer_b}")
    