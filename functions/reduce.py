# modules
from functools import reduce
arr = [10, 20, 30, 40]
result = reduce(lambda a, b: a + b, arr)
print(result)