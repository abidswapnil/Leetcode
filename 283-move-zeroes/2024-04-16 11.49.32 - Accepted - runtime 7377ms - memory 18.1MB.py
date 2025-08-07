class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
      i = 1
      while i < len(nums):
        while i > 0 and not nums[i-1] and nums[i]:
          nums[i], nums[i-1] = nums[i-1], nums[i]
          i -= 1
        i += 1
      
      return nums
        