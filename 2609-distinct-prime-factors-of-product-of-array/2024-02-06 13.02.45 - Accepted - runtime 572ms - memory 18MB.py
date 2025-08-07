class Solution:
    def distinctPrimeFactors(self, nums: List[int]) -> int:
      mx, mn = max(nums), min(nums)
      
      def isPrime(nmb):
        c, sett = 0, set()
        for i in range(1, int(nmb)+1):
          if not nmb % i and nmb-i not in sett: c += 1
          sett.add(i)
        
        return c == 2
      
      prod, res = 1, 0
      for n in nums: prod *= n
      for i in range(2, mx + 1):
        if isPrime(i) and not prod % i: res += 1
      
      return res 
