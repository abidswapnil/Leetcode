class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
      ans = 1
      for n in sorted(nums):
        if n == ans: ans += 1
      
      return ans