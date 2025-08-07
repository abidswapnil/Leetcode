class Solution:
    def maxStrength(self, nums: List[int]) -> int:
      # take three list to track positive, negative and zero 
      Z, P, N = [], [], []          
      
      for n in nums:
        if not n: Z += [n]
        elif n > 0: P += [n]
        else: N += [n]
      
      N.sort()
      # keep negative numbers and zero at later so that you get the max earlier.
      arr = P+N+Z                   
      prod, ans = arr[0], arr[0]
      for i in range(1, len(arr)):
        prod *= arr[i]
        ans = max(ans, prod)
        
      return ans