class Solution(object):
  def majorityElement(self, nums):
    x = {}
    max = 0
    for num in nums:
      if num not in x:
        x[num] = 1
      else:
        x[num] = x.get(num)+1
    for val in x:
      if x[val] > max:
        max = x[val]

    for i in x:
      if x[i] == max:
        return i

s = Solution()
print(s.majorityElement([3,2,3]))