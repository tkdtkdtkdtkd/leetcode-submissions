class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack=[]
        res=0
        for op in operations:
            if op=="+":
                stack.append(stack[-1]+stack[-2])
                res+=stack[-1]
            elif op=="D":
                stack.append(2*stack[-1])
                res+=stack[-1]
            elif op=="C":
                res-=stack[-1]
                stack.pop()
            else:
                stack.append(int(op))
                res+=stack[-1]
        return res