def calculate_grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    else:
        return "Fail"

students = [
    {"name": "Sinai", "age": 20, "marks": 85},
    {"name": "Jocab", "age": 21, "marks": 75},
    {"name": "Janet", "age": 19, "marks": 65},
    {"name": "Agness", "age": 22, "marks": 59},
    {"name": "Ben", "age": 20, "marks": 90}
]

for s in students:
    s["grade"] = calculate_grade(s["marks"])
    print(f"{s['name']} - Age: {s['age']} - Marks: {s['marks']} - Grade: {s['grade']}")
