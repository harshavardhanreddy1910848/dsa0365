from nltk.tokenize import sent_tokenize

text = """
NLP is useful.
It helps computers understand language.
Many applications use NLP.
"""

sentences = sent_tokenize(text)

print("Number of sentences:", len(sentences))