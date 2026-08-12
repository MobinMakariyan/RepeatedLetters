sentence = input("enter your sentences: ")

words = sentence.split()

max_length = 0
longest_words = []

for word in words:
    if len(word) > max_length:
        max_length = len(word)
        longest_words = [word]

    elif len(word) == max_length:
        longest_words.append(word)

print("Longest Words:")

for word in longest_words:
    print(word)

print("Length:", max_length)
