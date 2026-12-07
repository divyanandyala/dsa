# # brute force
# def happy_number(n):
#     while n != 1:
#         total = 0

#         while n > 0:
#             digit = n % 10
#             total += digit ** 2
#             n //= 10

#         n = total

#     return True

# print(happy_number(20))

# better

# def happy_number(n):
#     seen = set()

#     while n != 1:
#         if n in seen:
#             return False

#         seen.add(n)

#         total = 0

#         while n > 0:
#             digit = n % 10
#             total += digit ** 2
#             n //= 10

#         n = total

#     return True

# print(happy_number(19))
# print(happy_number(2))


def next_number(n):
    total = 0

    while n > 0:
        digit = n % 10
        total += digit ** 2
        n //= 10

    return total

# optimal
def happy_number(n):
    slow = n
    fast = next_number(n)

    while fast != 1 and slow != fast:
        slow = next_number(slow)
        fast = next_number(next_number(fast))

    return fast == 1


print(happy_number(19))