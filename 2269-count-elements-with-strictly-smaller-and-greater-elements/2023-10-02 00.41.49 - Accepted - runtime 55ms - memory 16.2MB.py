class Solution:
    def countElements(self, nums: List[int]) -> int:
      c = 0
      
      for n in nums:
        if min(nums)<n<max(nums): c += 1
      
      return c