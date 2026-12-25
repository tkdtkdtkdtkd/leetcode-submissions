class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

    def add(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_word = True


class Solution:
    def __init__(self):
        self.root = TrieNode()

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        m, n = len(board), len(board[0])
        for word in words:
            self.root.add(word)
        res, visit = set(), set()

        def dfs(r, c, node, word):
            if (
                r < 0
                or r == m
                or c < 0
                or c == n
                or (r, c) in visit
                or board[r][c] not in node.children
            ):
                return
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.is_word:
                res.add(word)
            dfs(r + 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c - 1, node, word)
            visit.remove((r, c))

        for r in range(m):
            for c in range(n):
                dfs(r, c, self.root, "")
        return list(res)
