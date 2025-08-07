class Solution:
    def distinctPrimeFactors(self, nums: List[int]) -> int:
      mx, mn = max(nums), min(nums)
      
      def isPrime(nmb):
        if nmb <= 1:
            return False
        if nmb <= 3:
            return True
        if nmb % 2 == 0 or nmb % 3 == 0:
            return False
        for i in range(5, int(math.sqrt(nmb)) + 1, 2):
            if nmb % i == 0:
                return False
        return True
      
      prod, res = 1, 0
      for n in nums: prod *= n
      for i in range(2, mx + 1):
        if isPrime(i) and not prod % i: res += 1
      
      return res 
