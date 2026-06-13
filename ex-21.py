import nltk

sentence = "The smart student solved the problem"

tokens = nltk.word_tokenize(sentence)

grammar = "NP: {<DT>?<JJ>*<NN>}"

cp = nltk.RegexpParser(grammar)

result = cp.parse(nltk.pos_tag(tokens))

print(result)