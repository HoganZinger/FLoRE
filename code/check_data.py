import json
from checker import *
import tqdm


# check negative samples for Formal Language Recognition
def check_judge_data(restart=6490):
    with open('judge_neg_pos.json', 'r', encoding="utf-8") as f:
        data = json.load(f)
    # positive_output = []
    # negative_output = []
    cnt = 0

    with open("task1_negative.json", "r", encoding="utf-8") as f:
        negative_output = json.load(f)

    for item in tqdm.tqdm(data):
        if cnt < restart:
            cnt += 1
            continue
        print(f"item {cnt}")
        rules = item['rules']
        string_ = item['string']
        true = item["true"]
        # if true:
        #     continue

        results = check(rules, string_)
        if results:
            positive = True
        else:
            positive = False

        if positive == true:
            if not true:
                negative_output.append(item)
                print(f"correct negative")
        else:
            print(f"wrong {true}")
            if not true:
                print(rules)
                print(string_)
        cnt += 1
        if cnt % 100 == 0:
            with open('task1_negative.json', 'w', encoding="utf-8") as f:
                json.dump(negative_output, f, ensure_ascii=False, indent=4)

    print(f"negative:{len(negative_output)}")

    with open('task1_negative.json', 'w', encoding="utf-8") as f:
        json.dump(negative_output, f, ensure_ascii=False, indent=4)


# check COT
def find_wrong_negative_COT():
    output = []
    with open('task1_negative.json', 'r', encoding="utf-8") as f:
        correct_negative = json.load(f)
    with open('judge_neg_pos.json', 'r', encoding="utf-8") as f:
        data = json.load(f)

    for item in tqdm.tqdm(data):
        correct = item["true"]
        if correct:
            continue

        # false negative, actually positive
        if item not in correct_negative:
            rules = item['rules']
            string_ = item['string']
            result = can_derive_with_path(rules, string_)
            if result:
                print(result)
            item["COT"] = result
            output.append(item)
        with open("negative2positive.json", "r", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=4)
            

if __name__ == "__main__":
    check_judge_data()
    # find_wrong_negative_COT()
