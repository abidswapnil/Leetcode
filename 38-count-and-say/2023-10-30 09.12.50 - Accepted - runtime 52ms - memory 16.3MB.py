class Solution:
  def countAndSay(self, n: int) -> str:
    s = '1'
    for _ in range(n-1):
      prev, c, x = None, 1, ''
      for i in range(len(s)):
        if prev:
          if prev != s[i]:
           x += str(c)+str(prev)
           c = 1
          else:
            c += 1
        prev = s[i]
      x += str(c) + str(prev)
      s = ''
      s += x
    return s