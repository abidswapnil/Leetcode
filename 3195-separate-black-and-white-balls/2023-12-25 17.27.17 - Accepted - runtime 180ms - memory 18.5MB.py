class Solution:
    def minimumSteps(self, s: str) -> int:
      swap, of = 0, 0
      
      m = {'1': 0, '0': 0}
      
      for d in s:
        if of:
          if d == '0':
            m[d] += 1
          if d == '1':
            swap += m['1']*m['0']
            m['0'] = 0
        if d == '1':
          of = 1
          m[d] += 1

      swap += m['1']*m['0']
      return swap