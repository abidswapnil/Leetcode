class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
      d, used = 0, 0
      
      while mainTank > 0:
        d += 10
        mainTank -= 1
        used += 1
        if used == 5 and additionalTank:
          mainTank +=1
          additionalTank -= 1
          used = 0
      
      return d