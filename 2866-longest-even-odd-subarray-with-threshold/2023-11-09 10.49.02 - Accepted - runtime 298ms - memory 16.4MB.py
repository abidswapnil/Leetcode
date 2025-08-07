class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
      stack, i, mx = [], 0, 0
      
      while i < len(nums):
        if nums[i] <= threshold:
          if stack:
            if stack[-1] % 2 == nums[i] % 2:
              stack = []
            else:
              stack.append(nums[i])
          if not stack and not nums[i]%2:
            stack.append(nums[i])
        else:
          stack = []
        mx = max(mx, len(stack))
        i += 1
        
      return mx
        
      return mx