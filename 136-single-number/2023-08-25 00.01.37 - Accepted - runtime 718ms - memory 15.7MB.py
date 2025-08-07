class Solution(object):
  def singleNumber(self, nums):
    temp = []
    for num in nums:
      if num not in temp:
        temp.append(num)
      else:
        temp.remove(num)
    return temp[0]

s = Solution()
print(s.singleNumber([4,1,2,1,2]))