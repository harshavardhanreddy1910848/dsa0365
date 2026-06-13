import random

words = ["dog", "run", "quickly"]

pos_tags = {
    "dog": ["NN"],
    "run": ["VB", "NN"],
    "quickly": ["RB"]
}

for word in words:
    tag = random.choice(pos_tags[word])
    print(word, ":", tag)