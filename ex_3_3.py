# 1. read a sentence
sentence = input("Enter a sentence: ")
# 2. split it into a list of words
words = sentence.split()
# 3. make an empty list for the reversed words
reversed_words = []
# 4. loop over the words, reverse each one, add it to the new list
for word in words:
    reversed_word = word[::-1]
    reversed_words.append(reversed_word)
result_v1 = " ".join(reversed_words)
# 5. join the reversed words into a string
#version 2
result_v2 = " ".join([word[::-1] for word in sentence.split()])

# 6. print it
print(result_v1)
print(result_v2)