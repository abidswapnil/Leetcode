class Solution(object):
  def missingNumber(self, nums):
    res = [x for x in range(len(nums)+1) if x not in nums]
    return res[0]
s = Solution()
print(s.missingNumber([9,6,4,2,3,5,7,0,1]))