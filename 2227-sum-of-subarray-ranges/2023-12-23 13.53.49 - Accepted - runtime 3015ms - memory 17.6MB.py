class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
      if len(nums) == 1:
        return 0

      l = 0
      r = 1
      m = max(nums[r], nums[l])
      n = min(nums[r], nums[l])
      res = 0
      while l < len(nums):
        if r < len(nums):
          m = max(m, nums[r])
          n = min(n, nums[r])
        else:
          l += 1
          r = l + 1
          if r < len(nums) and l < len(nums):
            m = max(nums[r], nums[l])
            n = min(nums[r], nums[l])
          else:
            break
        r += 1
        res += m-n
      
      return res