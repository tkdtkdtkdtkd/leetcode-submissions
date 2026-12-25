class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set()
        for word in words:
            for c in word:
                chars.add(c)
        adj = {c: [] for c in chars}
        inDegree = {c: 0 for c in chars}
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
                        inDegree[child] += 1
                    break
        q = deque()
        for c in inDegree:
            if inDegree[c] == 0:
                q.append(c)
        res = []
        while q:
            letter = q.popleft()
            res.append(letter)
            for nei in adj[letter]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)
        return "".join(res) if len(res) == len(chars) else ""
