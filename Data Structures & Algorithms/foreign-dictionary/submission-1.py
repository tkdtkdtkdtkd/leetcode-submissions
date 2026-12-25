class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set()
        for word in words:
            for c in word:
                chars.add(c)
        adj = {c: [] for c in chars}
        for i in range(len(words) - 1):
            word1, word2 = words[i], words[i + 1]
            min_len = min(len(word1), len(word2))
            if len(word1) > len(word2) and word1[:min_len] == word2[:min_len]:
                return ""
            for j in range(min_len):
                if word1[j] != word2[j]:
                    parent, child = word1[j], word2[j]
                    if child not in adj[parent]:
                        adj[parent].append(child)
                    break
        res = []
        visit, cycle = set(), set()

        def dfs(c):
            if c in cycle:
                return False
            if c in visit:
                return True
            cycle.add(c)
            for nei in adj[c]:
                if not dfs(nei):
                    return False
            cycle.remove(c)
            visit.add(c)
            res.append(c)
            return True

        for c in chars:
            if not dfs(c):
                return ""
        return "".join(res[::-1])
