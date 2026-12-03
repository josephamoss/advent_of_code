from aoc_2026.utils import read_input

import argparse

# -- ArgumentParser ---------------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--demo", action="store_true", help="Set if running against demo input")
args = parser.parse_args()
is_demo = args.demo

# -- Read Input -------------------------------------
data = read_input(day=2, demo=is_demo)

# -- Part 1 -----------------------------------------

pattern, steps = list("roygbv"), list(data[0])

cur_idx = 0
tar_idx: int
distance = 0

for i, color in enumerate(steps):
    tar_idx = pattern.index(color)
    if tar_idx < cur_idx:
        distance += len(pattern) - (cur_idx - tar_idx)
    if tar_idx == cur_idx:
        distance += len(pattern)
    if tar_idx > cur_idx:
        distance += (tar_idx - cur_idx)

    cur_idx = tar_idx

print(f"Part 1 Solution __ Distance robot travels: {distance}")

# -- Part 2 -----------------------------------------

max_distance = 0

color_map = {}
visited_arr = [0] * len(pattern)
distance_max = 0

# start at 0 (i.e. initial r from pattern)
color_idx = 0

# create hash map of colour counts
# mark only the present colours as 'to visit'
for s in steps:
    color_map[s] = color_map.get(s,0) + 1
    visited_arr[pattern.index(s)] = 1


for i in range(len(pattern)):
    # if visited all the colours - end
    if sum(visited_arr) == 0:
        break

    # from starting point, jump the largest possible distance to a different colour

    # calculate all the distances
    dist_arr = [(k - color_idx) % len(pattern) or len(pattern) for k in range(len(pattern))]

    # remove any jumps to already visited colours
    dist_final = [a*b for a,b in zip(visited_arr,dist_arr)]

    # jump to the farthest unvisited color
    max_distance = max(dist_final)
    distance_max += max_distance

    # set the new starting colour and mark it as visited
    color_idx = dist_arr.index(max_distance)
    visited_arr[color_idx] = 0

    # perform the jumps to the same colour
    color_key = pattern[color_idx]
    distance_max += len(pattern) * (color_map.get(color_key,0) - 1)


print(f"Part 2 Solution __ Distance for robot to travel from rearranged program : {distance_max}")

