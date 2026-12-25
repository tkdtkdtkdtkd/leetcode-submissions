class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n1, n2 = len(nums1), len(nums2)

        def get_kth(k, a, b):
            if len(a) > len(b):
                return get_kth(k, b, a)
            if not a:
                return b[k - 1]
            if k == 1:
                return min(a[0], b[0])
            i, j = min(len(a), k // 2), min(len(b), k // 2)
            if a[i-1] <= b[j-1]:
                return get_kth(k - i, a[i:], b)
            else:
                return get_kth(k - j, a, b[j:])

        if (n1 + n2) % 2:
            return get_kth((n1 + n2) // 2 + 1, nums1, nums2)
        else:
            return (
                get_kth((n1 + n2) // 2, nums1, nums2) + get_kth((n1 + n2) // 2 + 1, nums1, nums2)
            ) / 2
