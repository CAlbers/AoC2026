from pathlib import Path
from collections import Counter
import math

data = "r" + Path(__file__).with_name("input.txt").read_text()

#TIL:

waypoints = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6, 
}

def part1(data):
    movements = 0

    for i in range(1, len(data)):
        if waypoints[data[i]] == waypoints[data[i-1]]:
            diff=6
        elif waypoints[data[i]] < waypoints[data[i-1]]:
            print("Current value:", data[i], " - Previous value:", data[i-1], "Difference:", waypoints[data[i-1]] - waypoints[data[i]])
            diff = 6 - waypoints[data[i-1]] + waypoints[data[i]]
        else:
            diff = abs(waypoints[data[i]] - waypoints[data[i-1]])
        movements += diff
    print(movements)
    return

def part2(data):

    return

print("Part 1:", part1(data))
print("Part 2:", part2(data))