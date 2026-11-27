assignments = []

def add_assignment(name):
    assignments.append(name)
    print("Assignment added:", name)

def view_assignments():
    print("\nStudent Assignments:")
    for i, task in enumerate(assignments, 1):
        print(i, task)

add_assignment("Cloud Computing")
add_assignment("Artificial Intelligence")
add_assignment("DevOps Lab")

view_assignments()