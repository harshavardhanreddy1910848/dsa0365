def parse_cfg(sentence):
    words = sentence.split()

    determiners = ["the", "a"]
    nouns = ["student", "teacher", "book"]
    verbs = ["reads", "likes"]

    # Grammar requires exactly 5 words:
    # Det N V Det N
    if len(words) != 5:
        return "Invalid Sentence"

    d1, n1, v, d2, n2 = words

    if (d1 in determiners and
        n1 in nouns and
        v in verbs and
        d2 in determiners and
        n2 in nouns):

        parse_tree = {
            "S": {
                "NP": {
                    "Det": d1,
                    "N": n1
                },
                "VP": {
                    "V": v,
                    "NP": {
                        "Det": d2,
                        "N": n2
                    }
                }
            }
        }
        return parse_tree

    return "Invalid Sentence"


# Test Cases
sentences = [
    "the student reads a book",
    "a teacher likes the book",
    "student reads book",
    "the book likes a teacher",
    "reads the student book"
]

for s in sentences:
    print(f"\nInput: {s}")
    print(parse_cfg(s))