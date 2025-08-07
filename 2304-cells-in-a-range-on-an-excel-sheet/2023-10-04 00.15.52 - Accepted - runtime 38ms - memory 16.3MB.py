class Solution:
  def cellsInRange(self, s: str) -> List[str]:
    c = s.split(':')
    f, l, fn, ln = ord(c[0][0]), ord(c[1][0]), c[0][1], c[1][1]
    stack = []
    
    for i in range(f, l+1):
      for j in range(int(fn), int(ln)+1):
        st = chr(i) + str(j)
        stack.append(st)
        
    return stack