import nltk

patterns = [
    (r'.*ing$', 'VBG'),
    (r'.*ed$', 'VBD'),
    (r'.*', 'NN')
]

tagger = nltk.RegexpTagger(patterns)

print(tagger.tag(["playing", "walked", "dog"]))