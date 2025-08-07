
class Solution(object):
  def addDigits(self, num):
    if len(str(num)) == 1:
      return num

    S = sum([int(x) for x in str(num)])
    return s.addDigits(S)

s = Solution()
print(s.addDigits(num = 101))