class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

    def add(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True


class Solution:
    def __init__(self):
        self.root=TrieNode()

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        for w in words:
            self.root.add(w)
        m, n = len(board), len(board[0])
        res, visit = set(), set()

        def dfs(r, c, node, word):
            if (
                not (0 <= r < m and 0 <= c < n)
                or (r, c) in visit
                or board[r][c] not in node.children
            ):
                return
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.isWord:
                res.add(word)
            dfs(r + 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            dfs(r - 1, c, node, word)
            visit.remove((r, c))

        for r in range(m):
            for c in range(n):
                dfs(r, c, self.root, "")
        return list(res)
