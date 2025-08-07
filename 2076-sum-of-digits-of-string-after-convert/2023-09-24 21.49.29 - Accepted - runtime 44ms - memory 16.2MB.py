class Solution:
  def getLucky(self, s: str, k: int) -> int:
    st = ''
    for c in s:
      st += str(ord(c)-96)
      
    summ = 0
    for _ in range(1,k+1):
      for d in st:
        summ += int(d)
      st = str(summ)
      summ = 0
      
    return int(st)
        