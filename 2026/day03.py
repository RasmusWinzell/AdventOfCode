# Advent of Code 2026 Day 3, https://adventofcode.com/2026/day/3
# https://github.com/RasmusWinzell/AdventOfCode/blob/master/2026/day03.py
# This is the original solution
from collections import defaultdict

from aocd.models import Puzzle


# Solved in 1:06:29
def partA(input):
    # print(input)

    row_corners = defaultdict(list)
    col_corners = defaultdict(list)

    lines = input.splitlines()

    squares = 0
    # print("start")
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            if lines[r][c] == "#":
                # print(row_corners, col_corners)
                for c2 in row_corners[r]:
                    r2 = r + c2-c
                    if r2 >= 0 and lines[r2][c] == "#":
                        if lines[r2][c2] == "#":
                            squares += 1
                            # print(r2, c2, r, c)
                row_corners[r].append(c)
                col_corners[c].append(r)
    # print(squares)
    return squares



# Solved in 1:44:10
def partB(input):
    print(input)
    
    corners = set()

    lines = input.splitlines()

    squares = set()
    print("start")
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            # r,c bottom right
            if lines[r][c] == "#":
                for r2, c2 in corners:
                    # r2,c2 top right
                    dr, dc = r2-r, c-c2
                    r3, c3 = r+dc, c+dr
                    r4, c4 = r2+dc, c2+dr
                    is_square = False
                    if (r3, c3) in corners and (r4, c4) in corners:
                        squares.add((r,c, r4,c4))
                        is_square = True
                    print(r2, c2, r, c, r4, c4, r3, c3, is_square)
                corners.add((r,c))
    print(len(squares))
    return len(squares)


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=3)
    # for example in puzzle.examples:
    #     if example.answer_a:
    #         answer = partA(example.input_data)
    #         assert (
    #             str(answer) == example.answer_a
    #         ), f"Part A: Expected {example.answer_a}, got {answer}"
    partA("""#####
#####
#####
#####
#####""")
    # exit()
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

#     partB("""..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#..""")
#     partB("""#######
# #######
# #######
# #######
# #######
# #######
# #######""")
#     exit()

    if puzzle.answered_b:
        answer = partB(puzzle.input_data)
        assert (
            str(answer) == puzzle.answer_b
        ), f"Part B: Expected {puzzle.answer_b}, got {answer}"
    else:
        puzzle.answer_b = partB(puzzle.input_data)
        assert puzzle.answered_b, "Answer B not correct"
