class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        n1, n2 = len(nums1), len(nums2)
        half = (n1 + n2 + 1) // 2
        l, r = 0, n1
        while l <= r:
            m1 = (l + r) // 2
            m2 = (half) - m1
            max_left1 = nums1[m1 - 1] if m1 > 0 else -float("inf")
            min_right1 = nums1[m1] if m1<n1 else float("inf")
            max_left2 = nums2[m2 - 1] if m2 > 0 else -float("inf")
            min_right2 = nums2[m2] if m2<n2 else float("inf")
            if max_left1 <= min_right2 and max_left2 <= min_right1:
                if (n1 + n2) % 2:
                    return max(max_left1, max_left2)
                else:
                    return float((max(max_left1, max_left2) + min(min_right1, min_right2)) / 2)
            elif max_left1>min_right2:
                r=m1-1
            else:
                l=m1+1
        
