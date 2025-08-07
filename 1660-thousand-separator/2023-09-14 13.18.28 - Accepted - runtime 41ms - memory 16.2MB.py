class Solution:
  def thousandSeparator(self, n: int) -> str:
    c = 1
    s = ''
    if n >= 1000:
      lst = list(str(n))[::-1]
      for i in range(len(lst)):
        while c <= 3:
          c += 1
        lst.insert(c - 1, ".")
        s += ''.join(lst[:c])
        lst = lst[c:]
        
        if len(lst) <= 3 and lst:
          s += ''.join(lst[:c])
          break
        c = 1
      return s[::-1]
    
    return str(n)


s = Solution()
print(s.thousandSeparator(n=1234))
