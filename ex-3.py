from nltk.tokenize import word_tokenize

text = "The boys are playing football"

words = word_tokenize(text)

for word in words:
    print(word)