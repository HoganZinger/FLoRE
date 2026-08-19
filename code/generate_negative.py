import json
from checker import *
import random
from tqdm import tqdm

upper_words = ["A", "B", "C", "D", "E", "S"]
lower_words = [word.lower() for word in upper_words]


def random_modify_string(s, insert_chars):
    if not s:
        return random.choice(insert_chars)
    operation = random.choice(['remove', 'insert'])

    if len(s) == 1:
        operation = "insert"
    if operation == 'remove':
        # randomly pick a character and delete it
        index = random.randrange(len(s))
        new_s = s[:index] + s[index + 1:]
        print(f"Operation: Delete Character '{s[index]}' (at position {index})")
    else:
        # randomly pick a position to insert a random character.
        index = random.randrange(len(s) + 1)
        char_to_insert = random.choice(insert_chars)
        new_s = s[:index] + char_to_insert + s[index:]
        print(f"Operation: insert character '{char_to_insert}' at position {index} ")

    return new_s


def generate_negative(positive_path):
    with open(positive_path, 'r', encoding="utf-8") as f:
        positive = json.load(f)

    negative_path = positive_path.replace('positive', 'negative')

    for item in tqdm(positive, desc="generating negative samples"):
        rules = item['rules']
        string = item["string"]
        while True:
            if "replaced" in positive_path:
                new_string = random_modify_string(string, upper_words)
            else:
                new_string = random_modify_string(string, lower_words)
            results = check(rules, new_string)

            print("modified string", new_string)
            # print("parse result:", derivation, ", success:", success)

            if not results:
                print("Parse failed. A negative sample generated")
                break
        item["string"] = new_string
        item["COT"] = []
        item["true"] = False

    with open(negative_path, 'w', encoding="utf-8") as f:
        json.dump(positive, f, ensure_ascii=False, indent=4)

# generate_negative("judge_think.json")

