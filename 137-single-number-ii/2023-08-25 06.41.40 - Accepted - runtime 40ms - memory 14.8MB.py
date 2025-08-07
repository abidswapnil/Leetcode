class Solution(object):
  def singleNumber(self, nums):
    nums.sort()
    temp = []
    bin = 0
    for num in nums:
      if num not in temp:
        temp.append(num)
        if num == bin:
          temp.remove(bin)
      else:
        temp.remove(num)
        bin = num
    return temp[0]

s = Solution()
print(s.singleNumber([0,1,0,1,0,1,99]))