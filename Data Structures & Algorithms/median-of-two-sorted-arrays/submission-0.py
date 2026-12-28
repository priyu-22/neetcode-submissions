class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # brute force solution
        merged = nums1 + nums2
        merged.sort()

        totalLen = len(merged)
        if totalLen %2 == 0: # length is even
            return (merged[totalLen //2 -1] + merged[totalLen // 2]) / 2.0
        else:
            return merged[totalLen // 2]