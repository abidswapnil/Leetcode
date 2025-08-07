class Solution:
    def countEven(self, num: int) -> int:
      n = list(str(num))
      s = sum(int(x) for x in n)
      
      if not s % 2: return num // 2
      else:
        if num % 2: return num // 2
        else: return num // 2 - 1