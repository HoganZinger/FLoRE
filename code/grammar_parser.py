import random
from typing import List, Tuple, Optional, Dict


class Grammar:
    def __init__(self, rules_list: List[str]):
        """
        Input rules of grammar, each item formatted as:
          "LHS -> RHS"
        e.g.:
          "S -> S A D"
          "A c  -> e"
        Note: LHS and RHS are split by space

        rules: rules in processing
        grammar: rules that can be easily read
        """
        self.rules: List[Tuple[List[str], List[str]]] = []
        self.start: List[str] = []
        self.grammar: List[str] = []
        self._parse_rules(rules_list)
        self.integrate_grammar(rules_list)

    def _parse_rules(self, rules_list: List[str]):
        for i, rule in enumerate(rules_list):
            rule = rule.strip()
            if not rule or rule.startswith("#"):
                continue
            if "->" not in rule:
                raise ValueError(f"invalid rule：{rule}")
            lhs_str, rhs_str = rule.split("->", 1)
            # split rule by space
            lhs = lhs_str.strip().split()
            rhs = rhs_str.strip().split() if rhs_str.strip() != "" else []  # empty production rule: empty list
            self.rules.append((lhs, rhs))
            if i == 0:
                self.start = lhs  # Beginning string is set to be the left side of the first production rule

    def applicable_rules(self, state: List[str]) -> List[Tuple[int, int, List[str]]]:
        """
        For the current state (a sequence of symbols), check whether each rule can match at some position.
        Return a list where each element is a tuple: `(rule_index, pos, replacement)`,
        where `pos` is the starting position in `state` where `rule.lhs` matches,
        and `replacement` is the corresponding `rhs` sequence of symbols.

        """
        applicable = []
        for rule_index, (lhs, rhs) in enumerate(self.rules):
            n = len(lhs)
            for pos in range(len(state) - n + 1):
                if state[pos:pos + n] == lhs:
                    applicable.append((rule_index, pos, rhs))
        return applicable

    def integrate_grammar(self, rules_list: List[str]):
        gram_dict = {}
        for rule in rules_list:
            characters = rule.split("->")
            lhs, rhs = characters[0], characters[1]
            if lhs not in gram_dict:
                gram_dict[lhs] = [rhs]
            else:
                gram_dict[lhs].append(rhs)
        for lhs, rhs in gram_dict.items():
            item = lhs + "->"
            for rh in rhs:
                item += rh + "|"
            # remove the last |
            item = item[:-1]
            self.grammar.append(item.replace(" ", ""))


def derive_from_grammar(grammar: Grammar, end_sing="ε", min_steps: int = 8,
                        max_steps: int = 10, max_retries: int = 100) -> Dict[str, List[Dict[str, str]]]:
    """

    Function 1: Random Derivation to Generate a String
    Starting from `grammar.start`, randomly select applicable rules to replace matching substrings,
    until no further replacements can be made or `max_steps` is reached.
    Returns:

    * The final string
    * A list of derivation steps (each step represented as a string)

    """
    for retry in range(max_retries):
        current = grammar.start.copy()
        derivation_steps = []
        step = 0
        while step < max_steps:
            apps = grammar.applicable_rules(current)

            # # optional: Ensure that the initial steps of reasoning do not include any reasoning where
            # # characters are set to empty.
            # if step < 6:
            #     apps = [(rule_index, pos, rhs) for (rule_index, pos, rhs) in apps if end_sing not in rhs]
            # else:
            #     apps = apps

            if not apps:
                break  # Unable to continue derivation
            # randomly pick a applicable rule
            rule_index, pos, rhs = random.choice(apps)
            lhs, _ = grammar.rules[rule_index]
            former_str = " ".join(current).replace("ε", "").replace(" ", "")
            # replace the corresponding position
            current = current[:pos] + rhs + current[pos + len(lhs):]
            latter_str = " ".join(current).replace("ε", "").replace(" ", "")
            # Reconstruct the rule sequence to record the Chain of Thought (CoT), e.g.: "S -> A D"
            rule_selected = " ".join(lhs) + "->" + "".join(rhs).replace(" ", "")
            derivation_steps.append({
                "former": former_str,
                "latter": latter_str,
                "rule": rule_selected
            })
            step += 1
        final_str = " ".join(current).replace("ε", "").replace(" ", "")
        if len(derivation_steps) > min_steps:
            if not any(ch.isupper() for ch in final_str):
                return {
                    "rules": grammar.grammar,
                    "string": final_str,
                    "true": True,
                    "COT": derivation_steps
                }

    return {}
