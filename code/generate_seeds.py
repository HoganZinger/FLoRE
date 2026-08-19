import json
import random
from itertools import combinations
from tqdm import tqdm

# Limited Symbol Set
# upper_words = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T"
# , "U", "V", "W", "X", "Y", "Z"]
upper_words = ["A", "B", "C", "D", "E", "S"]
lower_words = [word.lower() for word in upper_words]
# numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
numbers = ["0", "1", "2"]
# special_characters = ["ε", "'", "+", "-", "*", "/", "=", "(", ")", "!", "@", "#", "$", "%", "&"]
special_characters = ["'", "+", "-", "*", "/", "=", "(", ")"]


def do_generate(rule_num, left, rule_length_range, choices_num, mode="context-free"):
    rules = []
    for i in range(rule_num):
        rule_length = random.randint(rule_length_range[0], rule_length_range[1])
        if mode == "context-free":
            if left:
                rule = left
            else:
                rule = random.choice(upper_words)
            signal = 0
        else:
            rule = ""
            signal = 2 if rule_length == 3 else random.randint(2, 3)

        for j in range(rule_length):
            choice = random.randint(0, choices_num - 1)
            if choice == 0:
                component = random.choice(upper_words)
            elif choice == 1:
                component = random.choice(lower_words)
            # elif choice == 2:
            #     component = random.choice(numbers)
            else:
                component = random.choice(special_characters)
            if j == signal:
                rule += " -> "
            rule += component + " "

        comps = rule.split(" -> ")
        # invalid replacement: A->A
        if comps[0].replace(" ", "") == comps[1].replace(" ", ""):
            rule_num += 1
            continue
        if rule in rules:
            rule_num += 1
        else:
            rules.append(rule)
    return rules


def generate_seed(rule_num, max_length=3):
    head_rules = do_generate(rule_num, "S", [1, 3], choices_num=2)
    context_free = do_generate(rule_num, None, [1, 3], choices_num=2)
    progress_rules = do_generate(random.randint(rule_num, 2 * rule_num), "", [3, 2*max_length],
                                 choices_num=2, mode="context-sensitive")

    recurse = []
    for rule in context_free:
        left, right = rule.split(" -> ")
        recurse_rule = left + " -> " + left + " " + left
        if recurse_rule not in recurse:
            recurse.append(recurse_rule)

    with open("seed/head_rules.json", "w") as f:
        json.dump(head_rules, f, ensure_ascii=False, indent=4)
    with open("seed/progress_rules.json", "w") as f:
        json.dump(progress_rules, f, ensure_ascii=False, indent=4)
    with open("seed/context_free.json", "w") as f:
        json.dump(context_free, f, ensure_ascii=False, indent=4)
    with open("seed/recursed_rules.json", "w") as f:
        json.dump(recurse, f, ensure_ascii=False, indent=4)
    # with open("seed/tail_rules.json", "w") as f:
    #     json.dump(end_rules, f, ensure_ascii=False, indent=4)



generate_seed(30)
