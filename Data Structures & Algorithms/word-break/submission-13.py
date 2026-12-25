class TrieNode:
    def __init__(self):
        self.children={}
        self.is_word=False

    def insert(self,word):
        cur=self
        for c in word:
            if c not in cur.children:
                cur.children[c]=TrieNode()
            cur=cur.children[c]
        cur.is_word=True

    def search(self,word,i,j):
        cur=self
        for c in word[i:j+1]:
            if c not in cur.children:
                return False
            cur=cur.children[c]
        return cur.is_word

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie=TrieNode()
        for word in wordDict:
            trie.insert(word)
        n=len(s)
        dp=[False]*(n+1)
        dp[n]=True
        t=max(len(w) for w in wordDict)
        for i in range(n-1,-1,-1):
            for j in range(i,min(n,i+t)):
                if trie.search(s,i,j):
                    dp[i]=dp[j+1]
                    if dp[i]: break
        return dp[0]