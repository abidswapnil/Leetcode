class Solution:
    def minimumSteps(self, s: str) -> int:
      swap, flag = 0, 0
      m = {'1': 0, '0': 0}
      
      for d in s:
        if flag:
          if d == '1':
            swap += m['1']*m['0']
            m['0'] = 0
          else: m[d] += 1  

        if d == '1':
          flag = 1
          m[d] += 1

      swap += m['1']*m['0']
      return swap