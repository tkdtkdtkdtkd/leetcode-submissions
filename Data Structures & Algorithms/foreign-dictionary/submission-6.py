class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars=set()
        for word in words:
            for c in word: chars.add(c)
        adj=defaultdict(set)
        for i in range(len(words)-1):
            word1,word2=words[i],words[i+1]
            min_len=min(len(word1),len(word2))
            if len(word1)>len(word2) and word1[:min_len]==word2[:min_len]:
                return ""
            for j in range(min_len):
                if word1[j]!=word2[j]:
                    if word2[j] not in adj[word1[j]]:
                        adj[word1[j]].add(word2[j])
                    break
        visit,cycle=set(),set()
        res=[]
        def dfs(i):
            if i in visit: return True
            if i in cycle: return False
            cycle.add(i)
            for nei in adj[i]:
                if not dfs(nei):
                    return False
            cycle.remove(i)
            visit.add(i)
            res.append(i)
            return True
        for c in chars:
            if not dfs(c): return ""
        return "".join(res[::-1]) if len(res)==len(chars) else ""
