class Solution:
    def bestClosingTime(self, customers: str) -> int:
      penalty = 0
      for log in customers:
        if log == 'Y': penalty += 1
        
      res = [(penalty, 0)]
      
      for i in range(1, len(customers)+1):
        if customers[i-1] == 'Y': penalty -= 1
        elif customers[i-1] == 'N': penalty += 1
        res += [(penalty, i)]

      
      res.sort(key=lambda x:x[0])
      
      return res[0][1]
