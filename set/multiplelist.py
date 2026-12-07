# brute force
# a = [1, 2, 3, 4]
# b = [2, 3, 5, 6]
# c = [3, 6, 7, 8]

# all_numbers = a + b + c
# unique = []

# for num in all_numbers:
#     count = 0

#     for item in all_numbers:
#         if num == item:
#             count += 1

#     if count == 1:
#         unique.append(num)

# print(unique)


# better force
a = [1, 2, 3, 4]
b = [2, 3, 5, 6]
c = [3, 6, 7, 8]

all_numbers = a + b + c

freq = {}

for num in all_numbers:
    freq[num] = freq.get(num, 0) + 1

unique = []

for num, count in freq.items():
    if count == 1:
        unique.append(num)

print(unique)

# optimal force
a = [1, 2, 3, 4]
b = [2, 3, 5, 6]
c = [3, 6, 7, 8]

freq = {}

for num in a + b + c:
    freq[num] = freq.get(num, 0) + 1

unique = {num for num in freq if freq[num] == 1}

print(unique)