# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Zaideen Issahaku
# Date: September 21, 2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# TODO: Create a dictionary with at least 3 students.
# Each value should be a list of at least 3 quiz scores.
gradebook = {
    # TODO: "Name": [score, score, score],
    "Maria": [88, 92, 79],
    # TODO: "Name": [score, score, score],
    "James": [70, 80, 90],
    # TODO: "Name": [score, score, score],
    "Aisha": [85, 85, 85],
}

name = input("Enter a student's name: ")

if name in gradebook:
    scores = gradebook[name]
    # your Step 3 code goes here
    # TODO: Compute the average using sum() and len()
    average = sum(scores) / len(scores)

    # TODO: Compute the highest score using max()
    highest = max(scores)

    # TODO: Count how many scores are strictly above the average.
    # There's no built-in for this — use a loop and a counter.
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1

    # TODO: Create a NEW list sorted highest-to-lowest.
    # Which function makes a new list instead of changing the original?
    sorted_scores = sorted(scores, reverse=True)

    # TODO: Print the full report — name, scores, average, highest,
    # above-average count, and the sorted list. Label everything clearly.
    print(name + ":", scores)
    print("  Average:", format(average, ".2f"))
    print("  Highest:", highest)
    print("  Scores above average:", above_count)
    print("  Sorted (highest to lowest):", sorted_scores)
else:
    # your Step 4 code goes here
    # TODO: Tell the user the name wasn't found
    print(name, "is not in the grade book.")

    # TODO: Ask if they'd like to add this student (Y/N)
    choice = input("Would you like to add " + name + "? Enter Y or N: ")

    if choice.upper() == "Y":
        # TODO: ask for scores as one comma-separated line
        # Example: 70,85,90
        raw_scores = input("Enter " + name + "'s scores, separated by commas: ")

        # TODO: split raw_scores on commas, then convert each
        # piece to an int to build a real list of numbers
        scores = []
        for piece in raw_scores.split(","):
            scores.append(int(piece))  # Turn each score into a number for math.

        # TODO: add the new student to gradebook
        gradebook[name] = scores

        print(name, "added!")
        # TODO: now run the SAME report logic from Step 3 on this student
        average = sum(scores) / len(scores)
        highest = max(scores)
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1
        sorted_scores = sorted(scores, reverse=True)

        print(name + ":", scores)
        print("  Average:", format(average, ".2f"))
        print("  Highest:", highest)
        print("  Scores above average:", above_count)
        print("  Sorted (highest to lowest):", sorted_scores)
