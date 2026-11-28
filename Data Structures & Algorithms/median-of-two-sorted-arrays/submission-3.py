# Runtime Complexity: O(m + n)
# Space Complexity: O(m + n)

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

        last_index = len(sorted_list) - 1

        return sorted_list[last_index // 2] if last_index % 2 == 0 else (sorted_list[last_index // 2] + sorted_list[(last_index // 2) + 1]) / 2





