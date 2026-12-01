from pathlib import Path
from collections import Counter
import math

data = Path(__file__).with_name("input.txt").read_text().splitlines()

#TIL: Counter is a thing in Python to easily convert an array/list into a dictionary 
#TIL: Counter even supports a .most_common that returns a List
#TIL: With List splicing which is 100% Pythonic you can also grab the least common ones
#TIL: Math.prod can easily calc the product of each entry in a list

def part1(data):

    cnt = Counter(data)
    best_three = [int(k) for k, v in cnt.most_common(3)]
    return(math.prod(best_three))

def part2(data):

    cnt = Counter(data)
    best_three = [int(k) for k, v in cnt.most_common()[-3:]]
    return(math.prod(best_three))

print("Part 1:", part1(data))
print("Part 2:", part2(data))