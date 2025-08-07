class Solution(object):
  def singleNumber(self, nums):
    list = []
    l = len(nums)
    for i in nums:
      count = nums.count(i)
      if count == 1:
        list.append(i)
    return list

s = Solution()
print(s.singleNumber([-1,0]))