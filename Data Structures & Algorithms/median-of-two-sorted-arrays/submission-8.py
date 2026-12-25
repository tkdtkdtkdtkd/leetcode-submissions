class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n1, n2 = len(nums1), len(nums2)
        if n1 > n2:
            return self.findMedianSortedArrays(nums2, nums1)
        l, r = 0, len(nums1)
        half = (n1 + n2 + 1) // 2
        while l <= r:
            m1 = (l + r) // 2
            m2 = half - m1
            left_max1 = nums1[m1 - 1] if m1 > 0 else -float("inf")
            right_min1 = nums1[m1] if m1 < n1 else float("inf")
            left_max2 = nums2[m2 - 1] if m2 > 0 else -float("inf")
            right_min2 = nums2[m2] if m2 < n2 else float("inf")
            if left_max1 <= right_min2 and left_max2 <= right_min1:
                if (n1 + n2) % 2:
                    return max(left_max1, left_max2)
                else:
                    return ((max(left_max1, left_max2)) + (min(right_min1, right_min2))) / 2
            elif left_max1 > right_min2:
                r = m1 - 1
            else:
                l = m1 + 1
