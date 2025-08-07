class Solution(object):
  def thirdMax(self, nums):
    first_max = max(nums)
    l1 = [x for x in nums if x != first_max]
    if bool(l1): second_max = max(l1)
    else: return first_max
    l2 = [x for x in l1 if x != second_max]
    if bool(l2):return max(l2)
    else: return first_max

s = Solution()
print(s.thirdMax([1,1,1]))