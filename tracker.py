# Importing Modules.
import json
import argparse


# Opening the JSON file as a mutable dictionary.
with open('tasks.json') as f:
    tasks = json.load(f)

parser = argparse.ArgumentParser(prog="tracker")
parser.add_argument("option", help="Actions that are to be done.")
args = parser.parse_args()

if args.option == "add":
    print("test pass")
