# 1. Read a sentence from the user
sentence = input("Enter a sentence: ")
# 2. Convert the sentence into lowercase (bonus)
sentence = sentence.lower()
# 3. Split the sentence into individual words
words = sentence.split()
# 4. Create an empty dictionary to store word counts
counts = {}
# 5. Loop through each word
for word in words:
# 6. If the word already exists, increase its count by 1
    counts[word] = counts.get(word,0)+1
# 7. Print each word and its count
for word, count in counts.items():
    print(f"{word} : {count}")