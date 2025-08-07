class Solution:
    def minMaxDifference(self, num: int) -> int:
      n = str(num)
      maxi = n
      mini = n.replace(n[0], '0')
      for d in n:
        if d < '9': 
          maxi = n.replace(d, '9')
          break
      return int(maxi) - int(mini)