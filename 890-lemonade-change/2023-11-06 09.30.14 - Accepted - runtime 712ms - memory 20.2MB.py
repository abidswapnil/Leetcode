class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
      five, ten, twenty = 0,0,0
      
      for i in range(len(bills)):
        if bills[i] == 5:
          five += 1
        if bills[i] == 10:
          ten +=1
          five -= 1
        if bills[i] == 20:
          twenty += 1
          if ten >= 1:
            ten -=1
            five -= 1
          else:
            five -= 3
        if ten < 0 or five < 0:
          return False
          
      return True