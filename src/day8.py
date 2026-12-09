from util import *
from collections import *
import copy
from functools import reduce
from math import prod, sqrt, floor

day = 8


def task1():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    seed = data[0].removeprefix("Seed: ")
    start = int(data[1].removeprefix("Password start: "))
    l = int(data[2].removeprefix("Password length: "))

    n = 0
    while len(seed) < start + l:
        extra = seed[n : 2 * n + 1]
        seed = seed + extra[::-1]
        n += 1
    password = seed[start - 1 : start + l - 1]
    ans = password
    print(ans)
    return ans


def dp(i, seed_length, memo):
    if i in memo:
        return memo[i]
    prev = source(i, seed_length)
    c = dp(prev, seed_length, memo)
    memo[prev] = c
    return c


# index of password -> phase it was generated in + offset inside phase
#   1-5: seed
# 1  6: seed 1
# 2  7-8: seed 3-2
# 3  9-11: seed 5-3
# 4  12-15: seed 7-4
# 5  16-20: seed 9-5
# 6  21-26: seed 11-6
# 7  27-33: seed 13-7

# length == seed + arhithmetic progression (1,2,3...) == seed + n * (1 + n) // 2 == seed + (n + n^2) // 2
# n   seed + (n + n^2) // 2 - n + 1 --- seed + (n + n^2) // 2: seed  (2n-1) - n


# get round from position i:
# i - seed == (n + n^2) // 2
# 2i - 2seed == n + n^2
# n^2 + n - 2i - 2seed = 0
# n = -1 +- sqrt(1 - 4 * -1 * (2i - 2seed)) // 2 == -1 +- sqrt(1 + 4 *(2i - 2seed)) // 2 == -1 + sqrt(1 + 8i - 8seed) // 2
def phase(i, seed_length):
    n = (-1 + sqrt(1 + 8 * i - 8 * seed_length)) / 2
    phase = floor(n) + 1
    phase_end_index = seed_length + (phase**2 + phase) / 2
    phase_start_index = int(phase_end_index - phase)

    offset = i - phase_start_index
    return (phase, offset)


def source(i, seed_length):
    n, offset = phase(i, seed_length)
    seed_start = n - 1
    seed_offset = n - offset
    return seed_start + seed_offset - 1


def task2():
    data = get_input_for_day(day)
    # data = get_input_for_file("test")
    seed = data[0].removeprefix("Seed: ")
    start = int(data[1].removeprefix("Password start: "))
    l = int(data[2].removeprefix("Password length: "))
    start = start + 100000000000000

    memo = {}
    for i, c in enumerate(seed):
        memo[i] = c

    password = ""
    for i in range(start - 1, start + l - 1):
        c = dp(i, len(seed), memo)
        password += c
    print(password)


task1()
task2()
