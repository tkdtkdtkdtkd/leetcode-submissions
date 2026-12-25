class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_word = True

    def search(self, word: str) -> bool:
        n = len(word)

        def dfs(i, node):
            for j in range(i, n):
                if word[j] == ".":
                    for child in node.children.values():
                        if dfs(j + 1, child):
                            return True
                    return False
                else:
                    if word[j] not in node.children:
                        return False
                    node = node.children[word[j]]
            return node.is_word

        return dfs(0, self.root)
