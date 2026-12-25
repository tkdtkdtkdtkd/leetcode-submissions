class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = target
        p1 = p2 = p3 = False

        for a, b, c in triplets:
            if a > x or b > y or c > z:
                continue

            p1 = p1 or (a == x)
            p2 = p2 or (b == y)
            p3 = p3 or (c == z)

            if p1 and p2 and p3:
                return True

        return p1 and p2 and p3
