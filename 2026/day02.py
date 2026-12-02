# Advent of Code 2026 Day 2, https://adventofcode.com/2026/day/2
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day02.py
# This is the cleaned solution

from aocd.models import Puzzle


# Solved in 0:19:44
def partA(input):
    total = current = 0
    for waypoint in map("roygbv".index, input):
        total += (waypoint - current) % 6 or 6
        current = waypoint
    return total

# Solved in 0:38:16
def partB(input):
    return len(input)*6-max(map("rvbgyo".index, input))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=2)

    puzzle_input = puzzle.input_data

    answer_a = partA(puzzle_input)
    answer_b = partB(puzzle_input)

    print(f"Answer A: {answer_a}, Answer B: {answer_b}")
    