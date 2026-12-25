import random


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def euclidean(x):
            return x[0] ** 2 + x[1] ** 2

        l, r = 0, len(points) - 1

        def partition(points, l, r):
            pivot_idx = random.randint(l, r)
            points[pivot_idx], points[r] = points[r], points[pivot_idx]
            pivot_value = euclidean(points[r])
            i = l
            for j in range(l, r):
                if euclidean(points[j]) <= pivot_value:
                    points[j], points[i] = points[i], points[j]
                    i += 1
            points[i], points[r] = points[r], points[i]
            return i

        def quickSort(points, l, r, k):
            if l >= r:
                return
            p = partition(points, l, r)
            if p == k:
                return
            elif p < k:
                quickSort(points, p + 1, r, k)
            else:
                quickSort(points, l, p - 1, k)

        quickSort(points, l, r, k)
        return points[:k]
