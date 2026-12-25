class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                pos, height = stack.pop()
                res = max((i - pos) * height, res)
                start = pos
            stack.append((start, h))

        while stack:
            pos, height = stack.pop()
            res = max((len(heights) - pos) * height, res)
        return res
