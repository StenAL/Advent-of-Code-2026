from util import *
from collections import *
import copy
from functools import reduce
from math import prod

day = 1


def task1():
    data = get_int_input_for_day(day)
    counts = Counter(data)
    most_popular = [e[0] for e in counts.most_common(3)]
    ans = prod(most_popular)
    return ans

def task2():
    data = get_int_input_for_day(day)
    counts = Counter(data)
    least_popular = sorted(counts.items(), key=lambda x: x[1])[:3]
    ans = prod(e[0] for e in least_popular)
    return ans


task1()
task2()
