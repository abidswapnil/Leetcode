class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
      n = sorted(nums)
      tar = n[-1]
      
      for i in range(len(nums)):
        if nums[i] == tar:return i  