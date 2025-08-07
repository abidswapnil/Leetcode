class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
      l, s, res = len(nums), sum(nums), []
      prev, prev_sum, c, su = None, 0, 0, 0

      for i in range(l):
        if prev:
          prev_sum += nums[i]*c - su
        res.append(abs(nums[i]*(l-i)-(s-su))+prev_sum)
        prev_sum = 0
        prev = nums[i]
        su += nums[i]
        c += 1

      return res
      