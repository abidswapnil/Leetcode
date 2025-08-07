class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
      a, b = float('inf'), float('-inf')   
    
      for n in nums:
        a = min(abs(n-0), a)
        
      for num in nums:
        if abs(num-0) == a:
          b = max(b,num)
      
      return b  