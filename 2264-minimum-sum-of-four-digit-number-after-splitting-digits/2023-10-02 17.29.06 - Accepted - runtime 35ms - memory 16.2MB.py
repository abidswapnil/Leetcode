class Solution:
    def minimumSum(self, num: int) -> int:
      numm = list(str(num))
      stack = []
      
      mn = float('inf')
      res = itertools.permutations(numm, 4)
      
      for i in res:
        stack.append(''.join(list(i)))
      
      for n in stack:
        mn = min(mn, int(n[:2])+int(n[2:]))

      return mn
