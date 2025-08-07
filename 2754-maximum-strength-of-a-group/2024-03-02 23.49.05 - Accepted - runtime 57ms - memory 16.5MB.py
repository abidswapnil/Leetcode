class Solution:
    def maxStrength(self, nums: List[int]) -> int:
      
      Z, P, N = [], [], []          
      
      for n in nums:
        if not n: Z += [n]
        elif n > 0: P += [n]
        else: N += [n]
      
      N.sort() 
      arr = P+N+Z                   # keep negative numbers and zero at later so that u get the max earlier.
      prod, ans = arr[0], arr[0]
      for i in range(1, len(arr)):
        prod *= arr[i]
        ans = max(ans, prod)
        
      return ans