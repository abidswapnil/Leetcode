class Solution:
    def minimumChairs(self, s: str) -> int:
      ans = 0

      dic = {'E':0}

      for i in s:
        if i == 'E': dic['E'] += 1
        else: dic['E'] -= 1
        ans = max(ans, dic['E'])

      return ans