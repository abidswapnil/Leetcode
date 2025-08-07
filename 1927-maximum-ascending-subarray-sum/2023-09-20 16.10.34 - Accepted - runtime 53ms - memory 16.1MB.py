class Solution:
  def maxAscendingSum(self, nums: list[int]) -> int:
    max_sum = float('-inf')
    stack = []
    for n in nums:
      if not stack or stack[-1] < n:
        stack.append(n)
      else:
        stack = [n]
      max_sum = max(max_sum, sum(stack))
      
    return max_sum
      

s = Solution()
print(s.maxAscendingSum(nums = [1,5,7,6,7,8,9,3,2,1,4,7,12]))