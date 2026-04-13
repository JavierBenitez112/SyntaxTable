import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from grammar import Grammar
from first_follow import compute_first, compute_follow
from parse_table import build_table, print_table, is_ll1

GRAMMAR_FILE = "grammar.txt"   

def load_grammar_from_file(path: str) -> str:
    abs_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), path)
    print(f"Cargando gramática desde:\n  {abs_path}\n")
    try:
        with open(abs_path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{abs_path}'")
        sys.exit(1)


def main():
    text = load_grammar_from_file(GRAMMAR_FILE)

    gram = Grammar(text)
    gram.display()

    first  = compute_first(gram)
    follow = compute_follow(gram, first)

    print("── FIRST ─────────────────────────────────")
    for nt in gram.nonterminals:
        print(f"  FIRST({nt}) = {{ {', '.join(sorted(first[nt]))} }}")

    print("\n── FOLLOW ────────────────────────────────")
    for nt in gram.nonterminals:
        print(f"  FOLLOW({nt}) = {{ {', '.join(sorted(follow[nt]))} }}")

    table = build_table(gram, first, follow)
    print_table(gram, table)

    ll1, conflicts = is_ll1(table)
    print("── LL(1) ─────────────────────────────────")
    if ll1:
        print("  La gramática ES LL(1). No hay conflictos.\n")
    else:
        print("  La gramática NO es LL(1). Conflictos encontrados:")
        for (nt, t), prods in conflicts.items():
            print(f"    [{nt}, {t}]: {' | '.join(prods)}")
        print()


if __name__ == "__main__":
    main()