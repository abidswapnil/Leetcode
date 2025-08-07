class Solution(object):
  def intersection(self, nums1, nums2):
    unique_array = []
    for num1 in nums1:
      if num1 in nums2 and num1 not in unique_array:
        unique_array.append(num1)
    return unique_array
