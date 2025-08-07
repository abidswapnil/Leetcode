class Solution:
    def bestClosingTime(self, customers: str) -> int:
      penalty = 0
      min_penalty = float('inf')
      ans = None
      
      for i in range(len(customers) + 1):
        if customers[i - 1] == 'Y': penalty -= 1
        elif customers[i - 1] == 'N': penalty += 1
        
        if penalty < min_penalty:
          min_penalty = penalty
          ans = i
          
      return ans
