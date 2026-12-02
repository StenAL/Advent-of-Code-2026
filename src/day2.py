from util import *
from collections import *
import copy
from functools import reduce
from math import prod

day = 2


def task1():
    data = get_input_for_day(day)[0]
    # data = get_input_for_file("test")
    waypoints = "roygbv"
    position = 0
    travelled = 0
    for destination in data:
        destination_index = waypoints.index(destination)
        if destination_index == position:
            distance = len(waypoints)
        else:
            distance = (destination_index - position) % len(waypoints)
        travelled += distance
        position = destination_index

    ans = travelled
    print(ans)
    return ans



def task2():
    data = get_input_for_day(day)[0]
    data = list(data)
    waypoints = "roygbv"
    position = 0
    travelled = 0

    while len(data) > 0:
        dst = waypoints[position]
        n = 0
        while dst not in data:
           dst = waypoints[(position - n) % len(waypoints)] 
           n += 1

        destination_index = waypoints.index(dst)
        if destination_index == position:
            distance = len(waypoints)
        else:
            distance = (destination_index - position) % len(waypoints)
        travelled += distance
        position = destination_index
        data.remove(dst)

    ans = travelled
    print(ans)
    return ans


task1()
task2()
