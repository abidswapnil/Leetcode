class Solution:
    def largestInteger(self, num: int) -> int:
      _num = list(str(num))
      n = sorted(_num)
      e, o = [], []

      for d in n:
        if int(d) % 2: o.append(d)
        else: e.append(d)

      for i in range(len(_num)):
        if int(_num[i]) % 2:
          _num[i] = o[-1]
          o.pop()
        else:
          _num[i] = e[-1]
          e.pop()
      
      return int(''.join(_num))