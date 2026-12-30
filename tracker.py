# Importing Modules.
import json
import argparse


# Opening the JSON file as a mutable dictionary.
with open('tasks.json') as f:
    tasks = json.load(f)

parser = argparse.ArgumentParser(prog="tracker")
args = parser.parse_args()

