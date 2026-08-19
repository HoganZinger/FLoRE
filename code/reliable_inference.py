from grammar_parser import *
import json
from tqdm import tqdm
import random


# task1: deductive
def generate_deductive():
    with open("rule_group.json", "r", encoding="utf-8") as f:
        rule_group = json.load(f)
    output = []

    rule_group = random.sample(rule_group, 10000)
    for rules_list in tqdm(rule_group):
        grammar = Grammar(rules_list)
        result = derive_from_grammar(grammar)
        if len(result) == 0:
            continue
        # print(result)
        # print(type(result))
        # print(len(result))
        output.append(result)

    print(f"{len(output)} results generated")
    with open("controlled.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=4)


# task2: inductive
# multiple strings generated from the same rule group
def generate_inductive_strings(num=5):
    with open("rule_group.json", "r", encoding="utf-8") as f:
        rule_group = json.load(f)
    output = []
    for rules_list in tqdm(rule_group):
        item = []
        grammar = Grammar(rules_list)
        iteration_num = num
        for i in range(iteration_num):
            result = derive_from_grammar(grammar)
            if len(result) == 0:
                iteration_num += 1
                continue
            string_ = result["string"]
            item.append(string_)

        output.append({"strings": item, "reference_answer": grammar.grammar})
    with open("inductive_test.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=4)
