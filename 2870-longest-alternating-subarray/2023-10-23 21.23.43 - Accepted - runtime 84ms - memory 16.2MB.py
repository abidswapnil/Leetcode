class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
      i, stack, res = 0, [], -1
      
      while i < len(nums)-1:
        diff = nums[i+1] - nums[i]
        if not stack and diff == 1:
          stack.append(diff)
        elif stack and (diff == 1 or diff == -1):
          if stack[-1] == diff:
            stack = []
          stack.append(diff)
        else: stack = []
        res = max(res, len(stack) + 1)
        i += 1
        
      return res if res > 1 else -1