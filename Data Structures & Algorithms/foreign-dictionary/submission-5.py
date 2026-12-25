class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars=set()
        for word in words:
            for c in word: chars.add(c)
        in_degree={c:0 for c in chars}
        adj=defaultdict(set)
        for i in range(len(words)-1):
            word1,word2=words[i],words[i+1]
            min_len=min(len(word1),len(word2))
            if len(word1)>len(word2) and word1[:min_len]==word2[:min_len]:
                return ""
            for j in range(min_len):
                if word1[j]!=word2[j]:
                    if word2[j] not in adj[word1[j]]:
                        in_degree[word2[j]]+=1
                        adj[word1[j]].add(word2[j])
                    break
        q=deque()
        for c in in_degree:
            if in_degree[c]==0: q.append(c)
        res=[]
        while q:
            c=q.popleft()
            res.append(c)
            for nei in adj[c]:
                in_degree[nei]-=1
                if in_degree[nei]==0:
                    q.append(nei)
        return "".join(res) if len(res)==len(chars) else ""