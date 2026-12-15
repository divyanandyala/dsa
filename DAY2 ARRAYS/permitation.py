# brute
# from itertools import permutations
# arr = [1, 2, 3]
# result = []
# for p in permutations(arr):
#     result.append(list(p))
# print(result)


# better
# def permutations(arr):
#     result = []
#     path = []
#     visited = [False] * len(arr)

#     def backtrack():
#         if len(path) == len(arr):
#             result.append(path.copy())
#             return

#         for i in range(len(arr)):
#             if not visited[i]:
#                 visited[i] = True
#                 path.append(arr[i])

#                 backtrack()

#                 path.pop()
#                 visited[i] = False

#     backtrack()
#     return result


# arr = [1, 2, 3]
# print(permutations(arr))

# optimal

def permutations(arr):
    result = []

    def backtrack(index):
        if index == len(arr):
            result.append(arr.copy())
            return

        for i in range(index, len(arr)):
            arr[index], arr[i] = arr[i], arr[index]

            backtrack(index + 1)

            arr[index], arr[i] = arr[i], arr[index]

    backtrack(0)
    return result


arr = [1, 2, 3]
print(permutations(arr))