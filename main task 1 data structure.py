
students = []


n = int(input("Enter number of students: "))


for i in range(n):
    name = input(f"Enter name of student {i + 1}: ")
    score = int(input(f"Enter score for {name} (0-100): "))


    students.append({"name": name, "score": score})


highest = students[0]["score"]
lowest = students[0]["score"]
passed_students = []


for student in students:
    score = student["score"]


    if score > highest:
        highest = score


    if score < lowest:
        lowest = score


    if score >= 50:
        passed_students.append(student["name"])


print("\nResults:")
print("Highest Score:", highest)
print("Lowest Score:", lowest)
print("Students who passed:", passed_students)


with open("results.txt", "w") as file:
    file.write("Results:\n")
    file.write(f"Highest Score: {highest}\n")
    file.write(f"Lowest Score: {lowest}\n")
    file.write("Students who passed:\n")

    for name in passed_students:
        file.write(name + "\n")

print("\nResults saved to results.txt")