# Advent of Code 2026 Day 3, https://adventofcode.com/2026/day/3
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day03.py
# This is the cleaned solution

from itertools import combinations

from aocd.models import Puzzle


# Solved in 1:06:29
def partA(input):
    corners = [(i for i, v in enumerate(l) if v=="#") for l in input.split()]
    edges = set((i,*e) for i, c in enumerate(corners) for e in combinations(c, 2))
    return len(edges&set((i+x-y,x,y) for i,x,y in edges))



# Solved in 1:44:10
def partB(input):
    corners = ((x, y) for y, l in enumerate(input.split()) for x, c in enumerate(l) if c=="#")
    edges = set((x, y, a-x, b-y) for (x,y), (a, b) in combinations(corners, 2) if a>=x and b>y)
    return len(edges&set((x-b, y+a, a, b) for x,y,a,b in edges))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=3)

    puzzle_input = puzzle.input_data

    answer_a = partA(puzzle_input)
    answer_b = partB(puzzle_input)

    print(f"Answer A: {answer_a}, Answer B: {answer_b}")
    