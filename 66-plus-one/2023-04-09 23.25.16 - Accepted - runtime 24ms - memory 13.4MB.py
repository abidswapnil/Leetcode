res_list = []
class Solution(object):
  def plusOne(self, digits):
    n = len(digits)
    i = n - 1
    while i >= 0:
      if digits[i] < 9:
        digits[i] += 1
        return digits
      else:
        digits[i] = 0
      i -= 1
    digits = [0] * (n + 1)
    digits[0] = 1
    return digits


answer = Solution()
print(answer.plusOne([1,2,3]))