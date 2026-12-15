# brute
from itertools import permutations
arr = [1, 2, 3]
result = []
for p in permutations(arr):
    result.append(list(p))
print(result)