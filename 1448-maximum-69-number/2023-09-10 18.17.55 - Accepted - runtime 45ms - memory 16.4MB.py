class Solution:
  def maximum69Number(self, num: int) -> int:
    s = list(str(num))
    c = 0
    
    for i in range(len(s)):
      if not c and s[i] == '6':
        s[i] = '9'
        c +=1
    return int(''.join(s))

s = Solution()
print(s.maximum69Number(num = 9999))