class Solution:
    def countBeautifulPairs(self, nums: List[int]) -> int:
      c = 0
      
      def isCoPrime(a,b):
        for k in range(2, max(a, b)+1):
          if not a%k and not b%k:
            return False
        return True
      
      for i in range(len(nums)):
        for j in range(i+1, len(nums)):
          f, l = int(str(nums[i])[0]), int(str(nums[j])[-1])
          if isCoPrime(f, l):
            c += 1
      return c