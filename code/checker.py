from collections import deque
import re
import multiprocessing


def _target_wrapper(func, args, kwargs, queue):
    try:
        result = func(*args, **(kwargs or {}))
        queue.put(("success", result))
    except Exception as e:
        queue.put(("error", str(e)))


def run_with_timeout(func, args=(), kwargs=None, timeout=3):
    queue = multiprocessing.Queue()
    p = multiprocessing.Process(
        target=_target_wrapper, args=(func, args, kwargs, queue)
    )
    p.start()
    p.join(timeout)

    if p.is_alive():
        p.terminate()
        p.join()
        return False
    elif not queue.empty():
        status, result = queue.get()
        return result
    else:
        return None


def parse_rules(rules):
    grammar = []
    for rule in rules:
        left, rights = rule.split('->')
        for right in rights.split('|'):
            grammar.append((left, right))
    return grammar


def apply_rules(s, rules):
    results = set()
    for left, right in rules:
        # 使用正则查找所有左部匹配的位置
        for match in re.finditer(re.escape(left), s):
            start, end = match.span()
            replaced = s[:start] + right.replace('ε', '') + s[end:]
            results.add(replaced)
    return results


def can_derive(rules, target, start="S", max_steps=10):
    grammar = parse_rules(rules)

    # check whether terminals of rules can cover terminals in target
    terminals = set()
    # terminal set of grammar
    for g in grammar:
        for character in g[1]:
            terminals.add(character)
    for s in target:
        if s not in terminals:
            # print(f"{s} not in {terminals}")
            return False

    visited = set()
    queue = deque()
    queue.append((start, 0))

    while queue:
        current, steps = queue.popleft()
        if steps > max_steps:
            continue
        if current == target:
            return True
        if (current, steps) in visited:
            continue
        visited.add((current, steps))

        next_states = apply_rules(current, grammar)
        for state in next_states:
            queue.append((state, steps + 1))
    return False


def check(rules, string_, timeout=5):
    return run_with_timeout(can_derive, args=(rules, string_), timeout=timeout)





def apply_rules_with_path(s, rules):
    results = []
    for left, right in rules:
        # 使用正则查找所有左部匹配的位置
        for match in re.finditer(re.escape(left), s):
            start, end = match.span()
            replaced = s[:start] + right.replace('ε', '') + s[end:]
            results.append((replaced, f"{s} → {replaced} (apply {left} -> {right})"))
    return results


def can_derive_with_path(rules, target, start="S", max_steps=10):
    grammar = parse_rules(rules)
    visited = set()
    queue = deque()
    queue.append((start, 0, [start]))  # 初始路径包含起点 S

    while queue:
        current, steps, path = queue.popleft()
        if steps > max_steps:
            continue
        if current == target:
            return path  # 返回路径
        if (current, steps) in visited:
            continue
        visited.add((current, steps))

        next_states = apply_rules_with_path(current, grammar)
        for next_str, explain in next_states:
            queue.append((next_str, steps + 1, path + [next_str]))
    return False
