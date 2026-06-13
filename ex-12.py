from nltk import CFG
from nltk.parse import EarleyChartParser

grammar = CFG.fromstring("""
S -> NP VP
NP -> 'John'
VP -> 'runs'
""")

parser = EarleyChartParser(grammar)

for tree in parser.parse(['John', 'runs']):
    print(tree)