class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList or beginWord == endWord:
            return 0
        m = len(beginWord)
        pattern_map = defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for i in range(m):
                pattern = word[:i] + "*" + word[i + 1 :]
                pattern_map[pattern].append(word)
        q = deque([beginWord])
        res = 1
        visited = set([beginWord])
        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                for i in range(m):
                    pattern = word[:i] + "*" + word[i + 1 :]
                    for nei in pattern_map[pattern]:
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
            res += 1
        return 0
