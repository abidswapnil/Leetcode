class Solution:
    def countHillValley(self, nums: List[int]) -> int:
      i, c, prev = 0, 0, None
      
      while i < len(nums)-1:
        if prev:
          if prev < nums[i] > nums[i+1] or prev > nums[i] < nums[i+1]:
            c += 1
            prev = nums[i]
        else: prev = nums[i]
        i += 1
      
      return c