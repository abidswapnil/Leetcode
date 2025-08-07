class Solution:
    def countElements(self, nums: List[int]) -> int:
      mn,mx,c = min(nums), max(nums), 0

      for n in nums:
        if mn<n<mx: c += 1
      
      return c