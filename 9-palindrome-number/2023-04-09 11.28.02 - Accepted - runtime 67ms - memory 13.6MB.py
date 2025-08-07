class Solution(object):
  def isPalindrome(self, x):
    num = str(x)[::-1]
    if num == str(x):
      return True
    else:
      return False



answer = Solution()
print(answer.isPalindrome(10))
