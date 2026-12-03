from util import *
from collections import *
import copy
from functools import reduce
from math import prod

day = 3


def task1():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    trees = defaultdict(set)
    for y, line in enumerate(data):
        for x, c in enumerate(line):
            if c == "#":
                trees[y].add((x, y))
    squares = 0
    for y, points in trees.items():
        for p1 in points:
            for p2 in points:
                if p1 == p2:
                    continue
                d = abs(p1[0] - p2[0])
                p3 = (p1[0], y + d)
                p4 = (p2[0], y + d)
                if y + d in trees and p3 in trees[y + d] and p4 in trees[y + d]:
                    squares += 1
    squares = squares // 2
    ans = squares
    print(ans)
    return ans




def task2():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    trees = set()
    for y, line in enumerate(data):
        for x, c in enumerate(line):
            if c == "#":
                trees.add((x, y))
    squares = 0
    for p1 in trees:
        for p2 in trees:
            if p1 == p2:
                continue
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            p3 = (p2[0] - dy, p2[1] + dx)
            p4 = (p3[0] - dx, p3[1] - dy)
            if p3 in trees and p4 in trees:
                squares += 1
    squares = squares // 4
    ans = squares
    print(ans)
    return ans


task1()
task2()
