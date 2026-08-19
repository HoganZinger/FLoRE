import json
from itertools import combinations
import tqdm
import random

# when choosing start, don't forget to make sure there must at least be a S -> UpperClass


def parse_entry(entry):
    left, right = entry.split("->")
    return {
        'original': entry.strip(),
        'left_set': set(left.strip().split()),  # left elements
        'right_set': set(right.strip().split())  # right elements
    }


def find_combinations(db1, db2, db3, m=1, n=1):
    # parse all sets
    parsed = [
        [parse_entry(e) for e in db1],
        [parse_entry(e) for e in db2],
        [parse_entry(e) for e in db3]
    ]

    results = []

    # all items in head seeds
    for e1 in tqdm(parsed[0], desc="processing"):
        # items in progress seeds
        candidates_db2 = [
            e2 for e2 in parsed[1]
            if e2['left_set'] & e1['right_set']
        ]
        # all possible m combinations
        for selected_db2 in combinations(candidates_db2, m):
            # right part of db2
            db2_rights = [e['right_set'] for e in selected_db2]
            # candidates in db3
            candidates_db3 = [
                e3 for e3 in parsed[2]
                if any(e3['left_set'] & right for right in db2_rights)
            ]

            # all possible groups
            for selected_db3 in combinations(candidates_db3, n):
                result = [e1["original"]]
                result.extend([e['original'] for e in selected_db2])
                result.extend([e['original'] for e in selected_db3])

                results.append(result)

    return results


def group_seeds(max_num=100000):
    with open("seed/head_rules.json", "r") as f:
        head_rules = json.load(f)
    with open("seed/tail_rules.json", "r") as f:
        tail_rules = json.load(f)
    with open("seed/progress_rules.json", "r") as f:
        progress_rules = json.load(f)

    group_size = random.randint(5, 8)
    tail_length = random.randint(1, 3)
    print("group and filtering…")
    result = find_combinations(head_rules, progress_rules, tail_rules, m=group_size-tail_length, n=tail_length)[:max_num]

    total = len(result)
    with open("rule_group.json", 'w') as f:
        f.write('[\n')  # 开始 JSON 数组
        for i, item in enumerate(tqdm(result, desc="Save progress", unit="instances")):
            json.dump(item, f, ensure_ascii=False, indent=4)
            if i < total - 1:
                f.write(',\n')  # 添加逗号分隔符
        f.write('\n]')  # 结束 JSON 数组