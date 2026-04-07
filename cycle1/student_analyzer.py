students = [
    {"name": "Davis", "grades": [85, 92, 78, 90], "subject": "Math"},
    {"name": "Jasmine", "grades": [92, 88, 95, 91], "subject": "Science"},
    {"name": "Okobolo", "grades": [78, 65, 70, 72], "subject": "Math"},
    {"name": "Smith", "grades": [55, 48, 60, 52], "subject": "Science"},
    {"name": "Johnson", "grades": [90, 95, 92, 88], "subject": "Math"},
]





def get_average(grades):
      if len(grades) == 0:
            return "Grade list is empty."
      else:
            total = 0 
            for grade in grades:
                  total = total + grade 
            average = total /len(grades)
            return round(average, 1)
print(get_average([85, 92, 78, 90,92, 88, 95, 91, 78, 65, 70, 72, 55, 48, 60, 52, 90, 95, 92, 88]))
print(get_average([]))

def classify(average):
        if average >= 90:
            return "Distinction"
        elif average >= 75:
            return "Merit"
        elif average >= 60:
            return "Pass"
        else:
            return "Fail"
print(classify(85))

def print_report(students):
    if len(students) == 0:
        print("Student list is empty.")
    else:
        for student in students:
            average = get_average(student["grades"])
            classification = classify(average)
            print(f"{student['name']} | Subject: {student['subject']} | Average: {average} | Classification: {classification}")
print_report(students)