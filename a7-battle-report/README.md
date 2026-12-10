# A7: Hero Builder Part 3

Runs four assertion test functions, loads a saved hero or uses a guest, validates level and round inputs, and prints a battle report with total and average damage.

## Run

Requires Python 3 and only its standard library. Open a terminal in this folder and run:

```sh
python hero_builder_part3.py
```

Enter a whole-number level from 1 to 20 and a nonnegative number of rounds. Zero rounds is supported. A missing save file or one with the wrong number of comma-separated fields falls back to a guest hero. Damage is random, so results vary.

## Sample run

![Program running](screenshot.webp)

The screenshot above was provided by the student. A separate test-run transcript with fictional sample inputs is in [sample-run.txt](sample-run.txt); random damage and test inputs may differ.

## Career Map discussion

**Prompt:** When should code raise an exception, and when should it use an assertion?

An exception handles a problem that can happen while the program runs, such as a user typing letters when a number is needed. An assertion checks a condition the programmer expects to be true and helps expose a mistake in the code. My battle program uses ValueError for invalid level input and an assertion to catch a negative damage total. Business software needs this distinction so it can guide users through input mistakes while making code bugs easier for developers to find.

## Credits

Based on the ITSS 3311 assignment starter. ChatGPT helped complete and test the code and prepare this portfolio.
