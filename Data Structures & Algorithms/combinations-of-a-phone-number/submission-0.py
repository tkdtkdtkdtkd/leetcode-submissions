class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        comb = []
        if not digits: return res
        num_to_char = [[] for _ in range(10)]
        num_to_char[2] = ["a", "b", "c"]
        num_to_char[3] = ["d", "e", "f"]
        num_to_char[4] = ["g", "h", "i"]
        num_to_char[5] = ["j", "k", "l"]
        num_to_char[6] = ["m", "n", "o"]
        num_to_char[7] = ["p", "q", "r", "s"]
        num_to_char[8] = ["t", "u", "v"]
        num_to_char[9] = ["w", "x", "y", "z"]

        def backtrack(i):
            if i == len(digits):
                res.append("".join(comb))
                return
            num = int(digits[i])
            for char in num_to_char[num]:
                comb.append(char)
                backtrack(i + 1)
                comb.pop()

        backtrack(0)
        return res
