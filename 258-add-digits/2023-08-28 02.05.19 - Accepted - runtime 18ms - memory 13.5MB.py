
class Solution(object):
  def addDigits(self, num):
    string = str(num)
    if len(string) == 1:
      return num

    S = sum([int(x) for x in string])
    return s.addDigits(S)

s = Solution()
print(s.addDigits(num = 101))