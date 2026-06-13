words = ["can", "run"]

tags = ["NN", "VB"]

if words[0] == "can":
    tags[0] = "MD"

print(list(zip(words, tags)))