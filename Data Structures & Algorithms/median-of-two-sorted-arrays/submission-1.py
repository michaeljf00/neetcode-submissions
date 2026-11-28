class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        i, j = 0, 0 

        sorted_list = []
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                sorted_list.append(nums1[i])
                i += 1
            elif nums1[i] > nums2[j]:
                sorted_list.append(nums2[j])
                j += 1
            else:
                sorted_list.append(nums1[i])
                sorted_list.append(nums2[j])
                i += 1
                j += 1

        if i < len(nums1):
            sorted_list += nums1[i:]
        if j < len(nums2):
            sorted_list += nums2[j:]

        left = 0
        right = len(sorted_list) - 1

        length = left + right

        return sorted_list[length // 2] if length % 2 == 0 else (sorted_list[length // 2] + sorted_list[(length // 2) + 1]) / 2





