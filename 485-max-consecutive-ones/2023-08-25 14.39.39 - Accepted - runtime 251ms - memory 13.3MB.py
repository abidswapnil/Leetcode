class Solution(object):
  def findMaxConsecutiveOnes(self, nums):
    c = 0
    res = 0
    for num in nums:
      if num == 1:
        c +=1
      else:
        c = 0
      if c>res:
        res = c
    return res
s = Solution()
print(s.findMaxConsecutiveOnes(nums = [1,1,0,1,1,1]))