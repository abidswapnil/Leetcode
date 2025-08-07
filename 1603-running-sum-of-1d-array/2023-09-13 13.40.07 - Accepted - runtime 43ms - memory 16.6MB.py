class Solution:
  def runningSum(self, nums: list[int]) -> list[int]:
    i = 1
    while i < len(nums):
      nums[i] = nums[i - 1] + nums[i]
      i += 1
    return nums
  
s = Solution()
print(s.runningSum(nums=[3,1,2,10,1]))
