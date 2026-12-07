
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






# better force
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


# optimal force

def union_optimal(arr1, arr2):

    i = 0
    j = 0

    result = []

    while i < len(arr1) and j < len(arr2):

        if arr1[i] < arr2[j]:

            if not result or result[-1] != arr1[i]:
                result.append(arr1[i])

            i += 1

        elif arr2[j] < arr1[i]:

            if not result or result[-1] != arr2[j]:
                result.append(arr2[j])

            j += 1

        else:

            if not result or result[-1] != arr1[i]:
                result.append(arr1[i])

            i += 1
            j += 1

    while i < len(arr1):

        if not result or result[-1] != arr1[i]:
            result.append(arr1[i])

        i += 1

    while j < len(arr2):

        if not result or result[-1] != arr2[j]:
            result.append(arr2[j])

        j += 1

    return result


arr1 = [1, 2, 3, 4, 5]
arr2 = [2, 3, 4, 6, 7]

print(union_optimal(arr1, arr2))