def agreement(subject, verb):
    singular = ["he", "she", "it"]

    if subject.lower() in singular:
        return verb.endswith('s')
    else:
        return not verb.endswith('s')

print(agreement("He", "runs"))