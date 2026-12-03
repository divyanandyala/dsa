
# brute force
def union_brute(arr1, arr2):
    result = []

    for num in arr1:
        if num not in result:
            result.append(num)

    for num in arr2:
        if num not in result:
            result.append(num)

    return result


arr1 = [1, 2, 3, 4]
arr2 = [3, 4, 5, 6]

print(union_brute(arr1, arr2))



# better
