class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        res=0
        for i,h in enumerate(heights):
            start=i
            while stack and stack[-1][1]>=h:
                pos,height=stack.pop()
                res=max(height*(i-pos),res)
                start=pos
            stack.append((start,h))
        while stack:
            pos,height=stack.pop()
            res=max(height*(len(heights)-pos),res)
        return res