students = [
    {"name": "Alice Johnson", "maths": 85, "english": 78, "science": 90},
    {"name": "Brian Smith", "maths": 69, "english": 73, "science": 66},
    {"name": "Chloe Davis", "maths": 91, "english": 88, "science": 95},
    {"name": "Daniel Kim", "maths": 58, "english": 62, "science": 55},
    {"name": "Emily Brown", "maths": 74, "english": 70, "science": 72},
    {"name": "Farah Ali", "maths": 49, "english": 54, "science": 57},
]

results = []

for student in students:
    average = round((student["maths"] + student["english"] + student["science"]) / 3, 2)

    if average >= 80:
        grade = "A"
        status = "Excellent"
    elif average >= 70:
        grade = "B"
        status = "Good"
    elif average >= 60:
        grade = "C"
        status = "Average"
    elif average >= 50:
        grade = "D"
        status = "Needs Improvement"
    else:
        grade = "F"
        status = "Fail"

    results.append(
        {
            "name": student["name"],
            "average": average,
            "grade": grade,
            "status": status,
        }
    )

class_average = round(sum(result["average"] for result in results) / len(results), 2)
highest_mark = max(result["average"] for result in results)
lowest_mark = min(result["average"] for result in results)

print("\n=== Class Grade Report ===")
print(f"{'Name':<20}{'Average':<10}{'Grade':<8}{'Status'}")
print("-" * 50)

for result in results:
    print(f"{result['name']:<20}{result['average']:<10}{result['grade']:<8}{result['status']}")

print("-" * 50)
print(f"{'Class Average:':<20}{class_average}")
print(f"{'Highest Mark:':<20}{highest_mark}")
print(f"{'Lowest Mark:':<20}{lowest_mark}")

print("\nSearch for a student by name")
while True:
    search_name = input("Enter a student name to search (or 'quit' to exit): ").strip()

    if not search_name:
        print("Please enter a name.")
        continue

    if search_name.lower() == "quit":
        print("Search session ended.")
        break

    search_name = search_name.title()
    found = False

    for result in results:
        if result["name"].lower() == search_name.lower():
            print(f"\n{result['name']} -> Average: {result['average']}, Grade: {result['grade']}, Status: {result['status']}")
            found = True
            break

    if not found:
        print("No student found with that name.")
