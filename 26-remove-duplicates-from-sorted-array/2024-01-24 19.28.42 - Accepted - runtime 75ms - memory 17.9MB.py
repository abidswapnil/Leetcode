class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
      b = nums[0]
      i, x, l = 1, 0, 0
      
      while i < len(nums):
        if nums[i] != b:
          x += 1
          l += 1
          b = nums[i]
          nums[x] = b
        i += 1
        
      return l+1

