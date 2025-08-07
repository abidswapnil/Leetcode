class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
      l, r = 0, 1
      prev = nums[l]
      ans = 1
      
      while r < len(nums):
        while r < len(nums) and prev < nums[r]:
          r += 1
          prev = nums[r-1]
          if r < len(nums) and prev >= nums[r]:
            ans = max(ans, r - l)
            l = r - 1
        while r < len(nums) and prev > nums[r]:
          r += 1
          prev = nums[r-1]
          if r < len(nums) and prev <= nums[r]:
            ans = max(ans, r - l)
            l = r - 1
        while r < len(nums) and prev == nums[r]:
          r += 1
          l += 1
        
      ans = max(ans, r - l)
      
      return ans
