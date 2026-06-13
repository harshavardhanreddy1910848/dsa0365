expression = "Human(Socrates)"

predicate = expression.split("(")[0]
argument = expression.split("(")[1].replace(")", "")

print("Predicate:", predicate)
print("Argument:", argument)