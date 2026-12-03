
# brute force
# def union_brute(arr1, arr2):
#     result = []

#     for num in arr1:
#         if num not in result:
#             result.append(num)

#     for num in arr2:
#         if num not in result:
#             result.append(num)

#     return result






# better
# def union_better(arr1, arr2):
#     result = set()

#     for num in arr1:
#         result.add(num)

#     for num in arr2:
#         result.add(num)

#     return list(result)


# arr1 = [1, 2, 3, 4]
# arr2 = [3, 4, 5, 6]

# print(union_better(arr1, arr2))


# optimal