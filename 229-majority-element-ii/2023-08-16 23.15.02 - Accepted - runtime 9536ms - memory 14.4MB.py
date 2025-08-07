class Solution(object):
  def majorityElement(self, nums):
    list = []
    l = len(nums)
    for i in nums:
      count = nums.count(i)
      if count > l/3 and i not in list:
        list.append(i)
    return list

s = Solution()
print(s.majorityElement([1]))