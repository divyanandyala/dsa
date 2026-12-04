# # brute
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

def happy_number(n):
    seen = set()

    while n != 1:
        if n in seen:
            return False

        seen.add(n)

        total = 0

        while n > 0:
            digit = n % 10
            total += digit ** 2
            n //= 10

        n = total

    return True

print(happy_number(19))
print(happy_number(2))