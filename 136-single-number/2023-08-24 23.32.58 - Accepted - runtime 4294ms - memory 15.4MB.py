class Solution(object):
  def singleNumber(self, nums):
    for num in nums:
      if nums.count(num) == 1:
        return num

s = Solution()
print(s.singleNumber([4,1,2,1,2]))