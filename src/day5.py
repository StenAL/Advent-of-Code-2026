from util import *
from collections import *
import copy
from functools import reduce
from math import prod
from itertools import product

day = 5


def evaluate(state: int, button: str) -> int:
    if button.isnumeric():
        if state == 0:
            return int(button)
        return int(str(state) + button)
    if button.startswith("*"):
        return state * int(button[1:])
    if button.startswith("/"):
        return state // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(state).replace(a, b))
    if button == "oct":
        return int(oct(state)[2:])
    if button == "bksp":
        if len(str(state)) == 1:
            return 0
        return int(str(state)[:-1])
    return 0


def task1():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    data = [e.strip("[").rstrip("]") for e in data[0].split(" ")]
    nums = {0}
    perms = list(product(data, repeat=3))
    perms += list(product(data, repeat=2))
    perms += list((e,) for e in data)
    for p in perms:
        state = 0
        for button in p:
            state = evaluate(state, button)
        nums.add(state)
    ans = sum(nums)
    print(ans)
    return ans


def evaluate2(state: int, button: str) -> int:
    n = ""
    if button.isnumeric():
        if state == 0:
            return int(button)
        n = str(state) + button
    if button.startswith("*"):
        n = str(state * int(button[1:]))
    if button.startswith("/"):
        n = str(state // int(button[1:]))
    if "->" in button:
        a, b = button.split("->")
        return int(str(state).replace(a, b))
    if button == "oct":
        n = oct(state)[2:]
    if button == "bksp":
        if len(str(state)) == 1:
            return 0
        return int(str(state)[:-1])

    if len(n) > 4:
        return state
    return int(n)


def task2():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    data = [e.strip("[").rstrip("]") for e in data[0].split(" ")]
    seen = set()
    q = [0]
    while len(q) > 0:
        e = q.pop(0)
        if e in seen:
            continue
        seen.add(e)
        for button in data:
            state = evaluate2(e, button)
            q.append(state)

    ans = sum(seen)
    print(ans)
    return ans


task1()
task2()
