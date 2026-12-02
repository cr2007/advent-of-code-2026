import math
from collections import Counter

line_count: Counter[int]

with open("input.txt", encoding="utf-8") as file:
    line_count = Counter(int( line.strip() ) for line in file)

most_common_vals = [key for key, count in line_count.most_common(3)]

print( math.prod(most_common_vals) )
