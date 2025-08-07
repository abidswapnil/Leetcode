class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
      s = 0
      for i in range(len(nums)):
        I = bin(i).count('1')
        if I == k:
          s += nums[i]
      
      return s