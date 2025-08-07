class Solution:
  def numIdenticalPairs(self, nums: list[int]) -> int:
    i, j = 0, 0 + 1
    stack = []
    
    while i < j < len(nums):
      if nums[i] == nums[j]:
        stack.append((i, j))
      if j == len(nums) - 1:
        i += 1
        j = i + 1
      else: j += 1
      
    return len(stack)


s = Solution()
print(s.numIdenticalPairs(nums = [1,2,3]))
