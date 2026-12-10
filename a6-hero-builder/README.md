# A6: Hero Builder Part 2

Checks hero names, IDs, and email formats using regular expressions, then saves the hero to a text file. On the next run, it offers to load the saved hero.

## Run

Requires Python 3 and only its standard library. Open a terminal in this folder and run:

```sh
python hero_builder_part2.py
```

Use a name containing letters and spaces, an ID with three letters followed by three digits, and a sample email such as hero@example.com. The program creates hero_save.txt in the current folder. Use fictional details only. It handles a missing save file, but a malformed existing save file can cause an error.

## Sample run

![Program running](screenshot.webp)

The screenshot above was provided by the student. A separate test-run transcript with fictional sample inputs is in [sample-run.txt](sample-run.txt); random damage and test inputs may differ.

## Career Map discussion

**Prompt:** What is an ETL pipeline and how is it different from an ELT pipeline?

ETL means extract, transform, and load: collect data, clean or reshape it, then put it into the destination system. ELT loads the collected data first and transforms it inside the destination system afterward. My hero builder follows a small part of the ETL pattern by checking names, IDs, and email formats before saving a record. In a business, those checks help keep badly formatted records from reaching reports that people use to make decisions.

## Credits

Based on the ITSS 3311 assignment starter. ChatGPT helped complete and test the code and prepare this portfolio.
