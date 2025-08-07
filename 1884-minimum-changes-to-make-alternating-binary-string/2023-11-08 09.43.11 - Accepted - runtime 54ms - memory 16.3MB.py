class Solution:
  def minOperations(self, s: str) -> int:
    l = len(s)
    a, b = '01'*math.ceil(l/2), '10'*math.ceil(l/2)
    c, d = 0, 0
    
    if l%2:
      a, b = a[:l], b[:l]
    
    for x, y in zip(s, a):
      if x != y:
        c +=1
    
    for i, j in zip(s, b):
      if i != j:
        d += 1
        
    return min(c, d)  