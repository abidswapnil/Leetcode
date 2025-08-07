class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
      l, r = 0, 0
      dic = {0:0, 1:0}
      longest = 0
      
      while r < len(nums):
        if dic[0] <= 1:
          dic[nums[r]] += 1
          r += 1

        if dic[0] > 1:
          longest = max(longest, r - l - 2)
          dic[nums[l]] -= 1
          l += 1
          
      longest = max(longest, r - l - 1)
      
      return longest