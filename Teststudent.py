# Student list
students = [
    {"id": 1, "name": "renjith"},
    {"id": 2, "name": "rahul"},
    {"id": 3, "name": "sruthi"}
]

# Input ID and search
search_id = int(input("Enter student id: "))

found = False
for student in students:
    if student["id"] == search_id:
        print("Student Name:", student["name"])
        found = True
        break

if not found:
    print("No student found with that ID.")