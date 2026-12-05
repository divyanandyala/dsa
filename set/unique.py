# # # better
# # text = "python java python sql html java"

# # words = text.split()
# # unique = []

# # for word in words:
# #     count = 0

# #     for item in words:
# #         if word == item:
# #             count += 1

# #     if count == 1:
# #         unique.append(word)

# # print(unique)

# # better version
# text = "python java python sql html java"

# words = text.split()
# freq = {}

# for word in words:
#     freq[word] = freq.get(word, 0) + 1

# unique = []

# for word, count in freq.items():
#     if count == 1:
#         unique.append(word)

# print(unique)

# optimal

text = "python java python sql html java"

freq = {}

for word in text.split():
    freq[word] = freq.get(word, 0) + 1

for word in text.split():
    if freq[word] == 1:
        print(word)