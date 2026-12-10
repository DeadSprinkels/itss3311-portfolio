# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Zaideen Issahaku
# Date: October 12, 2026
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import re
import random

# TODO: Paste your three functions from A5 here
# (create_hero, roll_damage, level_up) -- or use the
# provided reference solution if yours isn't working
def create_hero(name, role="Warrior"):
    # TODO: return a string like "Zara the Warrior"
    return name + " the " + role

def roll_damage(weapon, bonus=0):
    # TODO: roll a random base damage from 1 to 10
    base = random.randint(1, 10)

    # TODO: return the total damage AND a message describing it
    # Example message: "Sword deals 10 + 5 bonus = 15 damage!"
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

def level_up(current_level, xp_earned=50):
    # TODO: figure out how much XP is needed (current_level * 100)
    xp_needed = current_level * 100

    # TODO: if xp_earned is enough, return current_level + 1
    # otherwise, return current_level unchanged
    if xp_earned >= xp_needed:  # Exactly enough XP counts as a level up too.
        return current_level + 1
    else:
        return current_level

# TODO: Write a function that checks a name using regex.
# Letters and spaces only -- use re.fullmatch()
def is_valid_name(name):
    return bool(name.strip()) and bool(re.fullmatch(r"[A-Za-z ]+", name))

# TODO: Write a function that checks a hero ID.
# Must be exactly 3 letters followed by 3 digits
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", code))  # No extra characters.

# TODO: Write a function that checks an email address.
# Standard format: something@something.something
def is_valid_email(email):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:[.][A-Za-z0-9-]+)*[.][A-Za-z]{2,}"
    return bool(re.fullmatch(pattern, email))

# TODO: Before creating a new hero, check for a saved hero.
# Try to open hero_save.txt for reading. If the file does not
# exist, Python raises FileNotFoundError -- catch it with except
# and tell the player no saved hero was found.
loaded = False
try:
    with open("hero_save.txt", "r") as f:
        line = f.read()
    choice = input("Saved hero found. Load it? (Y/N): ")
    if choice.upper() == "Y":
        # TODO: split the line apart (it was comma-separated)
        # and print a welcome-back message using the pieces
        name, role, hero_id, email = line.strip().split(",")
        description = create_hero(name, role)
        print(f"Welcome back, {description}! (ID: {hero_id}, Email: {email})")
        loaded = True
except FileNotFoundError:
    print("No saved hero found. Let's create one!")

# TODO: Only ask for a new hero if loaded is still False
# (hint: indent Steps 2 and 3 under an if statement)
if not loaded:
    # TODO: Ask for a name. If is_valid_name() returns False,
    # print a message and ask again -- keep looping until valid.
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    # TODO: Repeat the same pattern for hero ID
    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- use 3 letters followed by 3 digits. Try again.")
        hero_id = input("Enter hero ID: ")

    # TODO: Repeat the same pattern for guild email
    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email -- use something@something.something. Try again.")
        email = input("Enter guild email: ")

    # TODO: Call create_hero() with the validated name
    role = "Warrior"
    description = create_hero(name)
    print(description)

    # TODO: Write name, role, hero_id, and email to a text file
    # Hint: separate the values with commas on one line
    with open("hero_save.txt", "w") as f:
        f.write(f"{name},{role},{hero_id},{email}")
    print("Hero saved!")
