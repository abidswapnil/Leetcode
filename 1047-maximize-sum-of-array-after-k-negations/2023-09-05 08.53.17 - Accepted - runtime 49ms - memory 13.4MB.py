class Solution(object):
  def largestSumAfterKNegations(self, nums, k):
    nums.sort()
    
    i = 0
    while k > 0:
      prev = nums[i]
      nums[i] = -nums[i]
      k -=1
      if prev < 0:
        nums.sort()
    
    return sum(nums)


s = Solution()
print(s.largestSumAfterKNegations(nums = [3,-1,0,2], k = 3))
#[-3,-2,-1]
