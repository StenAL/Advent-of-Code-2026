from util import *
from collections import *
import copy
from functools import reduce
from math import prod, ceil

day = 4


def instructions_match(instructions, target):
    repetitions = ceil(len(target) / len(instructions))
    repeated = (instructions * repetitions)[:len(target)]
    return all([target[i] == repeated[i] for i in range(len(target)) if target[i] != "?"])

def task1():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")

    total_instructions = 0
    colors = {"r", "o", "y", "g", "b", "v"}

    for line in data:
        line = line.rstrip("?")
        if len(line) == 0:
            total_instructions += 1
            continue

        acc = [""]
        for c in line:
            new_acc = []
            broke = False
            while len(acc) > 0:
                candidates = []
                candidate = acc.pop(0)
                if c != "?":
                    candidates.append(candidate + c)
                else:
                    for color in colors:
                        candidates.append(candidate + color)

                for e in candidates:
                    if instructions_match(e, line):
                        total_instructions += len(e)
                        broke = True
                        break
                    else:
                        new_acc.append(e)
                if broke: break
            acc = new_acc
            if broke: break
                
    ans = total_instructions
    print(ans)
    return ans

def shortest_repeating(s, colors):
    for i in range(len(s)):
        if i % 50 == 0:
            print(i)
        subs = s[:i + 1]
        if subs[-1] == ("?"):
            colored = [s[:i] + c for c in colors]
        else:
            colored = [s[:i + 1]]
        for subs in colored:
            repetitions = ceil(len(s) / len(subs))
            repeated = (subs * repetitions)[:len(s)]
            if all([s[j] == repeated[j] or s[j] == "?" or repeated[j] == "?" for j in range(len(s))]):
                return len(subs)
    return None



def task2():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    # data = get_input_for_file("test2")
    data = "".join(data)
    colors = {"r", "o", "y", "g", "b", "v"}
    n = shortest_repeating(data, colors)
    ans = n
    print(ans)
    return


task1()
task2()
