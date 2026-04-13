from grammar import Grammar
from first_follow import first_of_seq


def build_table(gram: "Grammar", first: dict, follow: dict) -> dict:
    table = {}
    for lhs, rhs in gram.productions:
        fa = first_of_seq(rhs, gram, first)
        prod_str = f"{lhs} -> {' '.join(rhs)}"
        for a in fa:
            if a != "ε":
                table.setdefault((lhs, a), []).append(prod_str)
        if "ε" in fa:
            for b in follow[lhs]:
                table.setdefault((lhs, b), []).append(prod_str)
    return table


def print_table(gram: "Grammar", table: dict):
    terminals = sorted({t for (_, t) in table} - {"$"}) + ["$"]

    nt_w   = max(len(nt) for nt in gram.nonterminals) + 2
    prod_w = max(
        (len(" | ".join(v)) for v in table.values()), default=10
    ) + 4
    prod_w = max(prod_w, 14)

    header = f"{'':>{nt_w}}" + "".join(f"{t:^{prod_w}}" for t in terminals)
    sep    = "─" * len(header)

    print("\n── Tabla de análisis sintáctico")
    print(header)
    print(sep)
    for nt in gram.nonterminals:
        row = f"{nt:>{nt_w}}"
        for t in terminals:
            cell = table.get((nt, t), [])
            val  = " | ".join(cell) if cell else ""
            row += f"{val:^{prod_w}}"
        print(row)
    print()


def is_ll1(table: dict) -> tuple:
    conflicts = {k: v for k, v in table.items() if len(v) > 1}
    return len(conflicts) == 0, conflicts