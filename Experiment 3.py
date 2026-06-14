def sentence_probability(sentence):

    words = sentence.split()

    if len(words) != 2:
        return 0.0

    np_probs = {
        "John": 0.6,
        "Mary": 0.4
    }

    vp_probs = {
        "runs": 0.5,
        "walks": 0.5
    }

    subject, verb = words

    if subject not in np_probs or verb not in vp_probs:
        return 0.0

    probability = 1.0 * np_probs[subject] * vp_probs[verb]
    return round(probability, 2)


# Test Cases
sentences = [
    "John runs",
    "John walks",
    "Mary runs",
    "Mary walks",
    "Peter runs"
]

for s in sentences:
    print(f"{s} -> {sentence_probability(s)}")