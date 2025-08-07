# what a dumbass way to think

class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
      a, b = str(low), str(high)
      l, h = len(a), len(b)
      
      num, res = [int(a[0])], []
      
      while len(num) < h:
        num += [num[-1] + 1]
        
        if len(num) == l and num[-1] < 10:
          numb = int(''.join(str(x) for x in num))
          if low <= numb <= high: res += [numb]
          num.pop(0)
          
        if num[-1] == 10 and l < h:
          l += 1
          num = [1]
          
      return res
      