from sklearn.feature_extraction.text import TfidfVectorizer

docs = [
    "NLP is interesting",
    "Machine learning and NLP",
    "Python programming"
]

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(docs)

print(matrix.toarray())