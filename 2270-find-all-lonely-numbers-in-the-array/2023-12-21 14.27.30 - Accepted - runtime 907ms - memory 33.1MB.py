class Solution:
    def findLonely(self, nums: List[int]) -> List[int]:
      nums.sort()
      stack, prev = [], None

      for i in range(len(nums)):
        if stack and nums[i] - stack[-1] in [0,1] or prev is not None and stack[-1] - prev in [0,1]:
          prev = stack.pop()
        stack.append(nums[i])

      if prev is not None and stack[-1] - prev in [0,1]:
        stack.pop()
      return stack