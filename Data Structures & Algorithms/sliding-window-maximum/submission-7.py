class SegmentTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * 2 * self.n
        for i in range(self.n):
            self.tree[i + self.n] = data[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = max(self.tree[i * 2], self.tree[i * 2 + 1])

    def query(self, left, right):
        l = left + self.n
        r = right + self.n
        res = -float("inf")
        while l < r:
            if l % 2:
                res = max(self.tree[l], res)
                l += 1
            if r % 2:
                r -= 1
                res = max(self.tree[r], res)
            l >>= 1
            r >>= 1
        return res


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        tree = SegmentTree(nums)
        res = []
        for i in range(0, len(nums) - k + 1):
            res.append(tree.query(i, i + k))
        return res
