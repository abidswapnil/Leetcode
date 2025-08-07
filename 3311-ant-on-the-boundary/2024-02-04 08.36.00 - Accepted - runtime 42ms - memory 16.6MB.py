class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
      summ, c = 0, 0
      for n in nums:
        summ += n
        if not summ: c += 1

      return c 