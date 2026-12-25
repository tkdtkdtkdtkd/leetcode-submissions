class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def dfs():
            token=tokens.pop()
            if token not in "+-*/":
                return int(token)
            a=dfs()
            b=dfs()
            if token=='+':
                return b+a
            elif token=='-':
                return b-a
            elif token=='*':
                return b*a
            elif token=='/':
                return int(b/a)
        return dfs()