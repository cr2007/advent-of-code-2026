import math
from collections import Counter

line_count: Counter[int]

with open("input.txt", encoding="utf-8") as file:
    line_count = Counter(int( line.strip() ) for line in file)

least_common_vals = [key for key, count in line_count.most_common()[:-4:-1]]

# print( line_count.most_common()[:-4:-1] )
print( math.prod(least_common_vals) )
