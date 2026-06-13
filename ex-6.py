from collections import defaultdict
import random

text = "I love NLP and I love Python"

words = text.split()

bigrams = defaultdict(list)

for i in range(len(words)-1):
    bigrams[words[i]].append(words[i+1])

word = random.choice(words)
result = [word]

for _ in range(10):
    if word in bigrams:
        word = random.choice(bigrams[word])
        result.append(word)

print(" ".join(result))