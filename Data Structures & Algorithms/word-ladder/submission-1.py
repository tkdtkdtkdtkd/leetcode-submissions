class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList or beginWord==endWord:
            return 0
        m=len(beginWord)
        wordSet=set(wordList)
        qb,qe=deque([beginWord]),deque([endWord])
        from_begin,from_end={beginWord:1},{endWord:1}
        while qb and qe:
            if len(qb)>len(qe):
                qb,qe=qe,qb
                from_begin,from_end=from_end,from_begin
            for _ in range(len(qb)):
                word=qb.popleft()
                for i in range(m):
                    for c in range(ord('a'),ord('z')+1):
                        char=chr(c)
                        if char==word[i]:
                            continue
                        new_word=word[:i]+char+word[i+1:]
                        if new_word not in wordSet:
                            continue
                        if new_word in from_end:
                            return from_begin[word]+from_end[new_word]
                        if new_word not in from_begin:
                            from_begin[new_word]=1+from_begin[word]
                            qb.append(new_word)
        return 0
