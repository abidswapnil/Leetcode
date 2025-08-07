class Solution:
  def convertToBase7(self, num: int) -> str:
    temp = ''
    x = num
    while abs(num) // 7 >=0:
      rem = abs(num)%7
      temp += str(rem)
      num = abs(num) // 7
      if num == 0:
        break
    if x < 0:
      return (temp+'-')[::-1]
    else: return temp[::-1]

s = Solution()
print(s.convertToBase7(num = 7))