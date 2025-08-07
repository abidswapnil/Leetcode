class Solution(object):
  def majorityElement(self, nums):
    x = {}
    max_occurrence = 0
    max_occured_number = 0
    for num in nums:
      if num not in x: x[num] = 1
      else: x[num] = x.get(num)+1
    for key in x:
      if x[key] > max_occurrence:
        max_occurrence = x[key]
        max_occured_number = key
        
    return max_occured_number
s = Solution()
print(s.majorityElement([2,2,1,1,1,2,2]))