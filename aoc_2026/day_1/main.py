from aoc_2026.utils import read_input

import operator

import argparse

# -- ArgumentParser ---------------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--demo", action="store_true", help="Set if running against demo input")
args = parser.parse_args()
is_demo = args.demo

# -- Read Input -------------------------------------
data = read_input(day=1, transformer=int, demo=is_demo)

# -- Part 1 -----------------------------------------

count_map = {}
result = 1

for id in data:
    if id not in count_map:
        count_map[id] = 1
    else:
        count_map[id] += 1

N = 3

# dict.items() returns view of k-v pairs in the form [('a', 10), ('b', 843), ...]
# operator.itemgetter(1) specifies sorting by the 2nd element of each tuple - i.e. the number of occurences
# reverse=True enables descending order
# final slice [:N] extracts the first N elements

res = sorted(count_map.items(), key=operator.itemgetter(1), reverse=True)[:N]
top_N = dict(res)

for key in top_N:
    result *= key

print(f"Part 1 Solution __ Product of 3 most common IDs: {result}")

# -- Part 2 -----------------------------------------

result_2 = 1

res_2 = sorted(count_map.items(), key=operator.itemgetter(1))[:N]
bot_N = dict(res_2)

for key in bot_N:
    result_2 *= key

print(f"Part 2 Solution __ Product of 3 least common IDs: {result_2}")

