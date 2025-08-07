class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
      if len(nums) == 1:
        return 0
      
      l, r, res = 0, 1, 0
      m, n = max(nums[r], nums[l]), min(nums[r], nums[l])

      while l < len(nums):
        if r < len(nums):
          m, n = max(m, nums[r]), min(n, nums[r])
        else:
          l += 1
          r = l + 1
          if r < len(nums) and l < len(nums):
            m, n = max(nums[r], nums[l]), min(nums[r], nums[l])
          else:
            break
        r += 1
        res += m-n
      
      return res