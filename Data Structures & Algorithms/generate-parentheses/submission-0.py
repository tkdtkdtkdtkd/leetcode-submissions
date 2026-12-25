class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def permutate(count_open, count_close, path):
            if count_close > count_open:
                return
            if len(path) == 2 * n:
                res.append(path[::])
                return
            if count_open < n:
                permutate(count_open + 1, count_close, path + "(")
            if count_close < count_open:
                permutate(count_open, count_close + 1, path + ")")

        permutate(0, 0, "")
        return res
