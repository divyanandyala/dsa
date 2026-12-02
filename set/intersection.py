
# # intersection

# arr1 = [1, 2, 2, 3, 4]
# arr2 = [2, 2, 3, 5]

# result = []

# for num in arr1:
#     if num in arr2:
#         if num not in result:
#             result.append(num)

# print(result)

# better


# arr1 = [1, 2, 2, 3, 4]
# arr2 = [2, 2, 3, 5]

# freq = {}

# for num in arr1:
#     freq[num] = 1

# result = []

# for num in arr2:
#     if num in freq:
#         if num not in result:
#             result.append(num)

# print(result)


# optimal using set
arr1 = [1, 2, 2, 3, 4]
arr2 = [2, 2, 3, 5]

set1 = set(arr1)
set2 = set(arr2)

result = list(set1 & set2)

print(result)


