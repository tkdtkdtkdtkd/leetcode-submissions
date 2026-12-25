class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def dfs():
            c=tokens.pop()
            if c not in "+-*/":
                return int(c)
            right,left=dfs(),dfs()
            if c=='+':
                return left+right
            elif c=='-':
                return left-right
            elif c=='*':
                return left*right
            else:
                return int(left/right)
        return dfs()
        