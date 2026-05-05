def calculate_average(marks):
    """Calculates the average from a list of marks."""
    return sum(marks) / len(marks) if marks else 0

def get_grade(average):
    """Determines the grade based on the average score."""
    if average >= 80: return "A"
    elif average >= 60: return "B"
    elif average >= 40: return "C"
    else: return "Fail"

# Data Storage
students = []
unique_names = set()

print("--- 🤖 Smart Student Profile Agent System ---")

while True:
    print("\nMain Menu:")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Name")
    print("4. Exit")

    choice = input("Select an option (1-4): ")

    match choice:
        case "1":
            name = input("Enter Student Name: ").strip()
            
            # Use of Set to prevent duplicates
            if name.lower() in {n.lower() for n in unique_names}:
                print(f"⚠️ Error: Student '{name}' already exists. Use a unique name.")
                continue

            try:
                age = int(input("Enter Age: "))
                # String Operation: split()
                marks_input = input("Enter marks for 3 subjects (comma-separated): ")
                marks = [float(m.strip()) for m in marks_input.split(",")]
                
                if len(marks) != 3:
                    print("⚠️ Please enter exactly 3 marks.")
                    continue
            except ValueError:
                print("⚠️ Invalid input. Age and Marks must be numbers.")
                continue

            # Core Logic & Decision Making
            avg = calculate_average(marks)
            grade = get_grade(avg)
            
            # Dictionary Storage
            student_profile = {
                "name": name,
                "age": age,
                "marks": marks,
                "average": avg,
                "grade": grade
            }
            
            students.append(student_profile)
            unique_names.add(name)
            print(f"✅ {name} added successfully!")

            # Agent Behavior (Automatic Feedback)
            if avg > 85:
                print("🌟 Agent Note: This is a Top Student!")
            elif avg < 40:
                print("📉 Agent Note: This student Needs Improvement.")

        case "2":
            if not students:
                print("No records found.")
                continue
            
            print("\n--- Registered Students ---")
            for s in students:
                # String Operation: join() and replace()
                marks_str = ", ".join(map(str, s['marks'])).replace(".0", "")
                print(f"Name: {s['name']} | Age: {s['age']} | Marks: [{marks_str}] | Avg: {s['average']:.2f} | Grade: {s['grade']}")

        case "3":
            query = input("Enter name to search: ").lower()
            found = False
            for s in students:
                # String Methods: lower() and find()
                if s['name'].lower().find(query) != -1:
                    print(f"🔍 Result Found: {s['name']} - Grade: {s['grade']} (Avg: {s['average']:.2f})")
                    found = True
            if not found:
                print("❌ No student matches that name.")

        case "4":
            print("Shutting down Agent System. Goodbye!")
            break

        case _:
            print("Invalid selection. Please try again.")