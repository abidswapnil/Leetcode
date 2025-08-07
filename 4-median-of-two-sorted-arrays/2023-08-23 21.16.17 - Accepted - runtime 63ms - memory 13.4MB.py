class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        merged_array = nums1 + nums2
        merged_array.sort()
        fi = 0
        li = len(merged_array) - 1
        mid = (fi + li) // 2 
        if len(merged_array) % 2 == 0:
            median = (merged_array[mid] + merged_array[mid + 1]) / 2.0 
            return median
        else:
            return merged_array[mid]

s = Solution()
print(s.findMedianSortedArrays(nums1=[1, 2], nums2=[3, 4]))
