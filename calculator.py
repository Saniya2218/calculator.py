students = []

while True:
    name = input("\nEnter student name (or 'done' to finish): ")
    if name.lower() == "done":
        break

    try:
        marks = float(input(f"Enter marks for {name}: "))
        if marks >= 90:
            grade, comment = "A", "Excellent!"
        elif marks >= 75:
            grade, comment = "B", "Good work "
        elif marks >= 50:
            grade, comment = "C", "Needs improvement "
        else:
            grade, comment = "F", "Fail Try again!"

      
        students.append({"name": name, "marks": marks, "grade": grade, "comment": comment})

 
        print(f"\n {name}'s Result:")
        print(f"Marks: {marks}")
        print(f"Grade: {grade}")
        print(f"Comment: {comment}")

    except ValueError:
        print("Invalid input! Please enter numeric marks.")


print("\n All Student Grades:")
for s in students:
    print(f"{s['name']} - Marks: {s['marks']} | Grade: {s['grade']} | {s['comment']}")
