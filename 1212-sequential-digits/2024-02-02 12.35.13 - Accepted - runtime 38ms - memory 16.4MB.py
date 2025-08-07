class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
      sl, sh = str(low), str(high)
      num = [int(sl[0])]
      l, h = len(sl), len(sh)
      res = []
      
      while len(num) <= l <= h:
        num += [num[-1] + 1]
        if len(num) == l:
          numb = int(''.join(str(x) for x in num))
          if low <= numb <= high and num[-1] < 10: res += [numb]
          elif l > h: break
          num.pop(0)
        if num[-1] == 10 and l <= h:
          l += 1
          num = [1]
      return res