class Solution:
    def averageValue(self, nums: List[int]) -> int:
      c, s = 0, 0
      for n in nums:
        if not n%3 and not n%2:
          s += n
          c += 1
      
      return s // c if c else 0