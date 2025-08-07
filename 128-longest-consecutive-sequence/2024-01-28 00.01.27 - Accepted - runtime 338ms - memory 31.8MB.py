class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
      nums[:] = set(nums)
      nums.sort()
      if not nums: return 0
      
      lenn, mx = 1, 0
      for i in range(1, len(nums)):
        if nums[i]-nums[i-1] == 1:lenn += 1
        else:
          mx = max(mx, lenn)
          lenn = 1
      return max(mx, lenn)