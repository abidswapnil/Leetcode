class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
      nums.sort()
      stack = []
      
      for n in nums:
        if n in stack:
          stack.pop()
        else: stack.append(n)
      
      s, n = len(stack), len(nums)
      
      return [(n-s)//2, s]