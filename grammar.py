import re

class Grammar:


    def __init__(self, text: str):
        self.productions: list = []
        self.nonterminals: list = []
        self.start: str = ""
        self._parse(text)

    def _split_arrow(self, line: str):
        for arrow in ['->', '→']:
            if arrow in line:
                parts = line.split(arrow, 1)
                return parts[0].strip(), parts[1]
        return None

    def _parse(self, text: str):
        seen_nts: set = set()
        raw_lines = []

        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            result = self._split_arrow(line)
            if result is None:
                continue
            lhs, rhs_raw = result
            if not lhs:
                continue
            raw_lines.append((lhs, rhs_raw))
            if lhs not in seen_nts:
                self.nonterminals.append(lhs)
                seen_nts.add(lhs)

        if not self.nonterminals:
            # Debug: mostrar las líneas que se leyeron
            print("DEBUG — líneas leídas del archivo:")
            for line in text.splitlines():
                print(f"  {repr(line)}")
            raise ValueError("No se encontraron producciones válidas. Revisa el formato del archivo.")

        self.start = self.nonterminals[0]

        for lhs, rhs_raw in raw_lines:
            for alt in rhs_raw.split("|"):
                symbols = alt.split()
                if not symbols:
                    symbols = ["ε"]
                self.productions.append((lhs, symbols))

    def is_nonterminal(self, symbol: str) -> bool:
        return symbol in set(self.nonterminals)

    def display(self):
        print("── Gramática ")
        current = None
        for lhs, rhs in self.productions:
            if lhs != current:
                if current is not None:
                    print()
                print(f"  {lhs} ->  {' '.join(rhs)}", end="")
                current = lhs
            else:
                print(f"\n  {'':>{len(lhs)}}  |  {' '.join(rhs)}", end="")
        print("\n")