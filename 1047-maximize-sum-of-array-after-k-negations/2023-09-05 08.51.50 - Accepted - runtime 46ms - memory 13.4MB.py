class Solution(object):
  def largestSumAfterKNegations(self, nums, k):
    nums.sort()
    stack = nums[0:k]
    nums = nums[k:]
    
    i = 0
    while k > 0:
      prev = stack[i]
      stack[i] = -stack[i]
      k -=1
      if prev < 0:
        stack.sort()
      
    
    return sum(stack+nums)

s = Solution()
print(s.largestSumAfterKNegations(nums = [3,-1,0,2], k = 3))
#[-3,-2,-1]
