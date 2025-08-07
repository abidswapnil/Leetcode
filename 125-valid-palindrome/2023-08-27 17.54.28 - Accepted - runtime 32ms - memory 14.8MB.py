class Solution(object):
  def isPalindrome(self, s):
    res = s.lower()
    a = ''.join([i for i in res if i.isalpha() or i.isdigit()])
    b = a[::-1]
    if a == b:
      return True
    else: return False
s = Solution()
print(s.isPalindrome(s = "0P"))