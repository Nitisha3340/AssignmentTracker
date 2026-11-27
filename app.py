assignments = []

def add_assignment(name):
    assignments.append(name)
    print("Assignment added:", name)

def view_assignments():
    print("\nStudent Assignments:")
    for i, task in enumerate(assignments, 1):
        print(i, task)

# New feature
def remove_assignment(name):
    if name in assignments:
        assignments.remove(name)
        print("Assignment removed:", name)
    else:
        print("Assignment not found")

add_assignment("Cloud Computing")
add_assignment("Artificial Intelligence")
add_assignment("DevOps Lab")

view_assignments()

remove_assignment("DevOps Lab")
view_assignments()