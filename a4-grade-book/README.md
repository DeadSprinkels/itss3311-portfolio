# A4: Student Grade Book Lookup

Looks up a student, calculates the average and highest score, counts scores above the average, and displays a sorted copy. It can also add a student for the current run.

## Run

Requires Python 3 and only its standard library. Open a terminal in this folder and run:

```sh
python grade_book_lookup.py
```

Enter Maria, James, or Aisha to look up the fictional sample records. To add a student, enter a new name, choose Y, and enter integers separated by commas. Records are not saved after the program closes. Non-numeric scores are not handled.

## Sample run

![Program running](screenshot.webp)

The screenshot above was provided by the student. A separate test-run transcript with fictional sample inputs is in [sample-run.txt](sample-run.txt); random damage and test inputs may differ.

## Career Map discussion

**Prompt:** Why does it matter whether a function changes the original data or works on a copy?

Changing the original data can affect other parts of a program that still need it in its original order. In my grade book, sorted(scores, reverse=True) makes a new list, so displaying scores from highest to lowest does not rearrange the stored scores. A business reporting tool might also need a sorted view while keeping records in the order they were entered. Using a copy lets the report change the display without changing the source data.

## Credits

Based on the ITSS 3311 assignment starter. ChatGPT helped complete and test the code and prepare this portfolio.
