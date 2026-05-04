#An array is a collection of elements stored in order.
# A table is data organized in rows & columns, like a spreadsheet.
# A database is a system used to store, manage and retrieve large amounts of structured data.

scores = []

def inputScores():
    for i in range(12):
        while True:
            try:
                score = float(input(f"Score for Student {i + 1}: "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Invalid! Enter 0-100")
            except ValueError:
                print("Invalid! Numbers only")

def getStudentScore(array, index):
    if index < 0 or index >= len(array):
        return "Invalid student"
    return array[index]

def calculateLetterGrade(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"

def calculateClassAverage(array):
    total = 0
    for score in array:
        total += score
    return total / len(array)

def findStudentsAboveThreshold(array, threshold):
    results = []
    for i in range(len(array)):
        if array[i] >= threshold:
            results.append(f"Student {i + 1}: {array[i]}")
    return results

def updateScore(array, index, newScore):
    if index < 0 or index >= len(array):
        return "Invalid student"
    if newScore < 0 or newScore > 100:
        return "Invalid score"
    array[index] = newScore
    return "Updated!"

"""
inputScores()

avg = calculateClassAverage(scores)
print(f"\nClass Average: {avg:.1f} ({calculateLetterGrade(avg)})")

num = int(input("\nLook up which student? (1-12): "))
found = getStudentScore(scores, num - 1)
print(f"Student {num}: {found} ({calculateLetterGrade(found)})")

t = float(input("\nShow students above what score? "))
above = findStudentsAboveThreshold(scores, t)
print("\n".join(above) if above else "None found")

u_num = int(input("\nUpdate which student? (1-12): "))
u_score = float(input("New score? "))
print(updateScore(scores, u_num - 1, u_score))
"""
"""
def main():

    choice = ""
    while choice != "4":
        print("\n--- Menu ---")
        print("1.) Get Student Score")
        print("2.) Calculate Letter Grade")
        print("3.) Calculate Class Average")
        print("4.) Find Students Above Threshold")
        print("5.) Update Score")
        print("6.) Quit")
        choice = input("Enter choice: ")

        if choice == "1":
            print("Get Student Score")
            avg = calculateClassAverage(scores)
            print(f"\nClass Average: {avg:.1f} ({calculateLetterGrade(avg)})")

        elif choice == "2":
            print("Calculate Letter Grade")
            num = int(input("\nLook up which student? (1-12): "))
            found = getStudentScore(scores, num - 1)
            print(f"Student {num}: {found} ({calculateLetterGrade(found)})")

        elif choice == "3":
            print("Calculate Class Average")
            t = float(input("\nShow students above what score? "))
            above = findStudentsAboveThreshold(scores, t)
            print("\n".join(above) if above else "None found")

        elif choice == "4":
            u_num = int(input("\nUpdate which student? (1-12): "))
            u_score = float(input("New score? "))
            print(updateScore(scores, u_num - 1, u_score))

        elif choice == "5":
            print("Find Student Above Threshold")


    main()
"""
def main():

    inputScores()

    choice = ""

    while choice != "6":
        print("\n--- Menu ---")
        print("1.) Get Student Score")
        print("2.) Calculate Letter Grade")
        print("3.) Calculate Class Average")
        print("4.) Find Students Above Threshold")
        print("5.) Update Score")
        print("6.) Quit")
        choice = input("Enter choice: ")

        if choice == "1":
            print("Get Student Score")
            try:
                num = int(input("\nLook up which student? (1-12): "))
                found = getStudentScore(scores, num - 1)
                if found == "Invalid student":
                    print("Invalid student number.")
                else:
                    print(f"Student {num}: {found} ({calculateLetterGrade(found)})")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "2":
            print("Calculate Letter Grade")
            try:
                num = int(input("\nEnter a student number (1-12): "))
                found = getStudentScore(scores, num - 1)
                if found == "Invalid student":
                    print("Invalid student number.")
                else:
                    print(f"Student {num} Letter Grade: {calculateLetterGrade(found)}")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "3":
            print("Calculate Class Average")
            avg = calculateClassAverage(scores)
            print(f"\nClass Average: {avg:.1f} ({calculateLetterGrade(avg)})")

        elif choice == "4":
            print("Find Students Above Threshold")
            try:
                t = float(input("\nShow students above what score? "))
                above = findStudentsAboveThreshold(scores, t)
                print("\n".join(above) if above else "None found")
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "5":
            try:
                print("Update Score")
                u_num = int(input("\nUpdate which student? (1-12): "))
                u_score = float(input("New score? "))
                print(updateScore(scores, u_num - 1, u_score))
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "6":
            print("Goodbye!")

        else:
            print("Invalid choice. Please enter 1-6.")

main()