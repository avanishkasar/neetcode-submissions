class TrieNode:
    def __init__(self):
        self.children: dict[str, "TrieNode"] = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            cur = cur.children.setdefault(ch, TrieNode())
        cur.end = True

    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return cur.end

    def starts_with(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return False
            cur = cur.children[ch]
        return True


def run_trie_ops(ops: list[tuple[str, str]]) -> list[bool | None]:
    t = Trie()
    out: list[bool | None] = []
    for op, arg in ops:
        if op == "insert":
            t.insert(arg)
            out.append(None)
        elif op == "search":
            out.append(t.search(arg))
        elif op == "starts_with":
            out.append(t.starts_with(arg))
    return out
