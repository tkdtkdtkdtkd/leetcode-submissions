class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if beginWord==endWord: return 1
        if endWord not in wordList: return 0
        pattern_map=defaultdict(set)
        m=len(wordList[0])
        for word in wordList:
            for i in range(m):
                pattern=word[:i]+'*'+word[i+1:]
                pattern_map[pattern].add(word)
        q=deque([beginWord])
        res=1
        visited=set([beginWord])
        while q:
            for _ in range(len(q)):
                word=q.popleft()
                if word==endWord: return res
                for i in range(m):
                    pattern=word[:i]+'*'+word[i+1:]
                    for nei_word in pattern_map[pattern]:
                        if nei_word not in visited:
                            visited.add(nei_word)
                            q.append(nei_word)
            res+=1
        return 0