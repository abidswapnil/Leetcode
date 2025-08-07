class Solution(object):
  def majorityElement(self, nums):
    x = {}
    max_occurrence, max_occurred_number = 0, 0
    for num in nums:
      if num not in x: x[num] = 1
      else: x[num] = x.get(num)+1
      if x[num] > max_occurrence:
        max_occurrence = x[num]
        max_occurred_number = num

    return max_occurred_number
s = Solution()
print(s.majorityElement([2,2,1,1,1,2,2,1,1,1,1,1]))