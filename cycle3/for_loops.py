def print_students(students):
    if len(students) == 0:
            print("Student list is empty.")
    for student in students:
        print(student)
print_students(["Davis", "Jasmine", "Okobolo", "Smith", "Johnson"])

def print_scores(students,scores):
     if len(students) == 0 or len(scores) == 0:
            print("empty list")
     else:
            for student, score in zip(students, scores):
                print(f"{student}: {score}")
print_scores(["Davis", "Jasmine", "Okobolo", "Smith", "Johnson"], [85, 92, 78, 90, 88])


def calculate_average(scores):
      if len(scores) == 0:
            return("Score list is empty.")
      else:
            total = 0
            for score in scores:
                  total = total + score
            average = total / len(scores)
            return f"class average: {average:.2f}"
print(calculate_average([85, 92, 78, 90, 88]))
print(calculate_average([]))

def classify_students(students, scores):
      if len(students) == 0 or len(scores) == 0:
            print("empty list")
      else:
            for student, score in zip(students,scores):
                  if score >= 90:
                        print(f"{student}:Distinction")
                  elif score >= 75:
                        print(f"{student}:Merit")
                  elif score >= 60:
                        print(f"{student}:Pass")
                  else:
                        print(f"{student}:Fail")
classify_students(["Davis", "Jasmine", "Okobolo", "Smith", "Johnson"], [85, 92, 78, 55, 90])
                                    
def top_student(students, scores):
      if len(students) == 0 or len(scores) == 0:
            print("empty list")
      else:
            highest = 0 
      top_student = ""
      for student, score in zip(students, scores):
            if score > highest:
                  highest = score
                  top_student = student 
      return f"top student: {top_student} with {highest}"
print(top_student(["Davis", "Jasmine", "Okobolo", "Smith", "Johnson"], [85, 92, 78, 55, 90]))
 #--------------------------------------------------------------  



def min_max(numbers: list) -> tuple:
      if len(numbers) == 0:
            return None, None
      lowest = min(numbers)
      highest = max(numbers)
      return lowest, highest
lowest, highest = min_max([12,43,54,65,4])
print(lowest,highest)

