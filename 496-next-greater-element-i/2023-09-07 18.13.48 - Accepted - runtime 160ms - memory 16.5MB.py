from typing import List


class Solution:
  
  def isGreater(self, n, nums: List[int]):
    l = len(nums)
    i = nums.index(n)
    res = [x for x in nums[i:l] if x > n]
    if res:
      return res[0]
    else:
      return -1
      
  def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
    return [s.isGreater(y, nums2) for y in nums1]


s = Solution()
print(s.nextGreaterElement([4,1,2], nums2 = [1,3,4,2]))