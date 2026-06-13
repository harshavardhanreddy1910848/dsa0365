import nltk

sentence = "The cat sits on the mat"

tokens = nltk.word_tokenize(sentence)

tags = nltk.pos_tag(tokens)

print(tags)