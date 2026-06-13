from nltk.corpus import wordnet

synsets = wordnet.synsets("bank")

for syn in synsets:
    print(syn.name(), "-", syn.definition())