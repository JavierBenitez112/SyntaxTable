from grammar import Grammar


def first_of_seq(seq: list, gram: "Grammar", first: dict) -> set:
    result = set()
    for sym in seq:
        if sym == "ε":
            result.add("ε")
            break
        if not gram.is_nonterminal(sym):
            result.add(sym)
            break
        without_eps = first[sym] - {"ε"}
        result |= without_eps
        if "ε" not in first[sym]:
            break
    else:
        result.add("ε")
    return result


def compute_first(gram: "Grammar") -> dict:
    first = {nt: set() for nt in gram.nonterminals}
    changed = True
    while changed:
        changed = False
        for lhs, rhs in gram.productions:
            before = len(first[lhs])
            if rhs == ["ε"]:
                first[lhs].add("ε")
            else:
                all_eps = True
                for sym in rhs:
                    if not gram.is_nonterminal(sym):
                        first[lhs].add(sym)
                        all_eps = False
                        break
                    first[lhs] |= first[sym] - {"ε"}
                    if "ε" not in first[sym]:
                        all_eps = False
                        break
                if all_eps:
                    first[lhs].add("ε")
            if len(first[lhs]) > before:
                changed = True
    return first


def compute_follow(gram: "Grammar", first: dict) -> dict:
    follow = {nt: set() for nt in gram.nonterminals}
    follow[gram.start].add("$")
    changed = True
    while changed:
        changed = False
        for lhs, rhs in gram.productions:
            for i, sym in enumerate(rhs):
                if not gram.is_nonterminal(sym):
                    continue
                before = len(follow[sym])
                beta = rhs[i + 1:]
                fb = first_of_seq(beta, gram, first) if beta else {"ε"}
                follow[sym] |= fb - {"ε"}
                if "ε" in fb:
                    follow[sym] |= follow[lhs]
                if len(follow[sym]) > before:
                    changed = True
    return follow