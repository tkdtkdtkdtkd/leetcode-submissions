class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

    def insert(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_word = True

    def search(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return cur.is_word


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)
        dp[n] = True
        t=0
        trie=TrieNode()
        for word in wordDict:
            t=max(t,len(word))
            trie.insert(word)
        for i in range(n-1,-1,-1):
            for j in range(i,min(n,i+t)):
                if trie.search(s[i:j+1]):
                    if dp[j+1]:
                        dp[i]=True
                        break
        return dp[0]