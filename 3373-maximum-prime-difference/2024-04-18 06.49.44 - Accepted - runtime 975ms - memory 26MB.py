class Solution:
    def maximumPrimeDifference(self, nums: List[int]) -> int:
      def isPrime(num):
        if num == 1: return False
        for j in range(2, int(num**0.5)+1):
          if not num%j: return False
        return True

      res = 0
      prev = None

      for i in range(len(nums)):
        if isPrime(nums[i]):
          if prev is None: res = 0
          else: res = max(res, i - prev)
          prev = min(prev, i) if prev is not None else i

      return res