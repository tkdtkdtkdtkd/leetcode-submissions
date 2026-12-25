class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def get_kth(a, b, m, n, a_start, b_start, k):
            if m > n:
                return get_kth(b, a, n, m, b_start, a_start, k)
            if m == 0:
                return b[b_start + k - 1]
            if k == 1:
                return min(a[a_start], b[b_start])
            i = min(m, k // 2)
            j = min(n, k // 2)
            if a[a_start + i - 1] > b[b_start + j - 1]:
                return get_kth(a, b, m, n - j, a_start, b_start + j, k - j)
            else:
                return get_kth(a, b, m - i, n, a_start + i, b_start, k - i)

        n1, n2 = len(nums1), len(nums2)
        total = n1 + n2
        return (
            get_kth(nums1, nums2, n1, n2, 0, 0, (total + 1) // 2)
            if total % 2
            else (
                get_kth(nums1, nums2, n1, n2, 0, 0, total // 2)
                + get_kth(nums1, nums2, n1, n2, 0, 0, total // 2 + 1)
            )
            / 2
        )