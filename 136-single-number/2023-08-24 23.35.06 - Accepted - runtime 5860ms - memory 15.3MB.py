class Solution(object):
  def singleNumber(self, nums):
    x = [num for num in nums if nums.count(num) == 1]
    return x[0]
s = Solution()
print(s.singleNumber([4,1,2,1,2]))