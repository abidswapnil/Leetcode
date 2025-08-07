class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
      nums.sort()
      i, res = 0, []
      
      for q in queries:
        s = 0
        while i < len(nums) and s + nums[i] <= q:
          s += nums[i]
          i += 1
          if i > len(nums): break
        res.append(i)
        i = 0
      
      return res