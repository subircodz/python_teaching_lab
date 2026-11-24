def calculate_grade(mark):
    if mark >= 80:
        return "A"
    if mark >= 60:
        return "B"
    if mark >= 40:
        return "C"
    return "Needs improvement"

marks = [92, 76, 54, 32]
for mark in marks:
    print(mark, "->", calculate_grade(mark))
