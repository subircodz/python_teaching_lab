import pandas as pd

term_one = pd.DataFrame({"name": ["Asha", "Ravi"], "marks": [80, 75]})
term_two = pd.DataFrame({"name": ["Mina", "Tara"], "marks": [90, 88]})
all_students = pd.concat([term_one, term_two], ignore_index=True)
print(all_students)
