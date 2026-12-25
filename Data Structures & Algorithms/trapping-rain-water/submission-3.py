class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        stack = []
        res = 0
        for i in range(len(height)):
            while stack and height[i] >= height[stack[-1]]:
                bottom = stack.pop()
                if not stack:
                    break
                left = stack[-1]
                h = min(height[i], height[left]) - height[bottom]
                w = i - left - 1
                res += w * h
            stack.append(i)
        return res
