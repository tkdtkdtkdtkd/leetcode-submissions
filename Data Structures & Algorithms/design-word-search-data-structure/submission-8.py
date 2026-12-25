class PrefixTree:
    def __init__(self):
        self.children={}
        self.is_word=False

class WordDictionary:

    def __init__(self):
        self.tree=PrefixTree()

    def addWord(self, word: str) -> None:
        cur=self.tree
        for c in word:
            if c not in cur.children:
                cur.children[c]=PrefixTree()
            cur=cur.children[c]
        cur.is_word=True

    def search(self, word: str) -> bool:
        def dfs(i,node):
            cur=node
            for j in range(i,len(word)):
                if word[j]=='.':
                    for child in cur.children.values():
                        if dfs(j+1,child): return True
                    return False
                else:
                    if word[j] not in cur.children: return False
                    cur=cur.children[word[j]]
            return cur.is_word
        return dfs(0,self.tree)
                    
