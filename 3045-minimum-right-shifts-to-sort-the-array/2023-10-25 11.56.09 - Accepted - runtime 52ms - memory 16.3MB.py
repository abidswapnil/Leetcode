class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
      x = max(nums)
      i = nums.index(x)
      l = len(nums)
      if nums == sorted(nums):
        return 0
      elif nums[:i] == sorted(nums[:i]) and nums[i+1:] == sorted(nums[i+1:]) and nums[0] > nums[l-1]:
        return l-i-1
      
      return -1