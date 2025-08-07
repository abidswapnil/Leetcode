class Solution:
    def minMaxGame(self, nums: List[int]) -> int:
      i, mn, stack = 0, 1, []
      
      if len(nums) == 1:
        return nums.pop()
      
      while True:
        while i < len(nums):
          if mn:
            stack.append(min(nums[i], nums[i+1]))
            mn = 0
          else:
            stack.append(max(nums[i], nums[i+1]))
            mn = 1
            
          i += 2
        nums = stack
        stack = []
        i = 0
        if len(nums) == 1:
          return nums.pop()