class Solution:
  def replaceDigits(self, s: str) -> str:
    res = ''
    prev = None
    for char in s:
      if char.isdigit():
        res += chr(ord(prev)+int(char))
      else: res += char
      prev = char
      
    return res
  
s = Solution()
print(s.replaceDigits(s = "a1c1e1"))