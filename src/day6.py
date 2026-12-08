from util import *
from collections import *
import copy
from functools import reduce
from math import prod
from itertools import product

day = 6


def task1():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    g = defaultdict(set)
    for line in data:
        origin, to = line.split("-")
        origin, *to = [int(e) for e in [origin] + to.split(",")]
        g[origin].update(to)
        for el in to:
            g[el].add(origin)

    while len(g) > 1:
        corners = [e for e in g if len(g[e]) == 2 or len(g[e]) == 1]
        for e in corners:
            del g[e]
            for k, v in g.items():
                if e in v:
                    v.remove(e)

    [ans] = g
    print(ans)
    return ans


def task2():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    # one = (11, 20)
    # two = (10, 22)
    # three = (12, 20)
    one = (47, 30)
    two = (29, 59)
    three = (56, 35)
    expected_d_two_one = (two[0] - one[0], two[1] - one[1])
    expected_d_three_one = (three[0] - one[0], three[1] - one[1])
    expected_d_three_two = (three[0] - two[0], three[1] - two[1])
    graph = defaultdict(list)
    for line in data:
        origin, to = line.split("-")
        origin, *to = [int(e) for e in [origin] + to.split(",")]
        graph[origin] += to
        for el in to:
            graph[el].append(origin)

    corners = [e for e in graph if len(graph[e]) == 2]

    for corner in corners:
        g = copy.deepcopy(graph)
        coords = {corner: (0, 0)}
        q = [corner]
        row_starts = {}
        is_row_start = False
        while len(q) > 0:
            e = q.pop(0)
            x, y = coords[e]
            # print(e, (x, y), end="")
            valid_neighbors = [n for n in g[e] if n not in coords]
            if len(valid_neighbors) == 0:
                break
            # initial case: take random neighbor (one with lower id for consistency)
            if len(coords) == 1:
                # print(" start")
                next = min(n for n in valid_neighbors)
                coords[next] = (x + 1, y)
                row_starts[y] = e
                q.append(next)
            # special case for second to last row
            elif y == 39 and len(valid_neighbors) == 2:
                # print(" in row 39")
                sorted_neighbors_of_neighbors = []
                for n in valid_neighbors:
                    seen_neighbors_of_neighbors = [x for x in g[n] if x in coords]
                    # print(n, seen_neighbors_of_neighbors)
                    if len(seen_neighbors_of_neighbors) == 2:
                        next = n
                        coords[next] = (x + 1, y)
                        q.append(next)
            elif y == 40:
                # print(" in row 40")
                next = min(n for n in valid_neighbors)
                coords[next] = (x + 1, y)
                row_starts[y] = e
                q.append(next)
            # continue walking neighbors of that until end of row is reached (== node with just 1 neighbor not in seen)
            elif len(valid_neighbors) == 2 and not is_row_start:
                # print(" in row")
                sorted_neighbors_of_neighbors = []
                for n in valid_neighbors:
                    valid_neighbors_of_neighbors = [x for x in g[n] if x not in coords]
                    sorted_neighbors_of_neighbors.append(
                        (len(valid_neighbors_of_neighbors), n)
                    )
                sorted_neighbors_of_neighbors.sort()
                # print(sorted_neighbors_of_neighbors)
                next = sorted_neighbors_of_neighbors[0][1]
                coords[next] = (x + 1, y)
                q.append(next)
            # once that happens, backtrack to start of row, and choose other neigbor
            elif len(valid_neighbors) == 1:
                # print(" corner")
                row_start = row_starts[y]
                row_start_neighbors = [n for n in g[row_start] if n not in coords]
                next = row_start_neighbors[0]
                row_starts[y + 1] = next
                coords[next] = (0, y + 1)
                q.append(next)
                is_row_start = True
            # in rows 2-N, choose initial neighbor so that it goes in the same direction as already processed row (indicated by neighbors of the chose tile having >0 neighbors in seen)
            elif is_row_start:
                # print(" row start")
                is_row_start = False
                sorted_neighbors_of_neighbors = []
                for n in valid_neighbors:
                    seen_neighbors_of_neighbors = [x for x in g[n] if x in coords]
                    # print(n, seen_neighbors_of_neighbors)
                    if len(seen_neighbors_of_neighbors) == 2:
                        next = n
                        coords[next] = (x + 1, y)
                        q.append(next)

        actual_d_two_one = (coords[2][0] - coords[1][0], coords[2][1] - coords[1][1])
        actual_d_three_one = (coords[3][0] - coords[1][0], coords[3][1] - coords[1][1])
        actual_d_three_two = (coords[3][0] - coords[2][0], coords[3][1] - coords[2][1])
        # print(f"expected 2-1: {expected_d_two_one}, actual: {actual_d_two_one}")
        # print(f"expected 3-1: {expected_d_three_one}, actual: {actual_d_three_one}")
        # print(f"expected 3-2: {expected_d_three_two}, actual: {actual_d_three_two}")
        if (
            expected_d_two_one == actual_d_two_one
            and expected_d_three_one == actual_d_three_one
        ):
            offset_x = one[0] - coords[1][0]
            offset_y = one[1] - coords[1][1]
            ans = f"{coords[2026][0] + offset_x},{coords[2026][1] + offset_y}"
            print(ans)
            return ans


task1()
task2()
