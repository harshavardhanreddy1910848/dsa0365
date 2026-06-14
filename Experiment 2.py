def check_agreement(subject, verb):

    subject_features = {
        "he": "singular",
        "she": "singular",
        "it": "singular",
        "they": "plural"
    }

    verb_features = {
        "runs": "singular",
        "writes": "singular",
        "run": "plural",
        "write": "plural"
    }

    if subject not in subject_features or verb not in verb_features:
        return False

    return subject_features[subject] == verb_features[verb]


# Test Cases
tests = [
    ("he", "runs"),
    ("he", "run"),
    ("they", "run"),
    ("they", "writes"),
    ("she", "writes")
]

for sub, vb in tests:
    print(sub, vb, "->", check_agreement(sub, vb))