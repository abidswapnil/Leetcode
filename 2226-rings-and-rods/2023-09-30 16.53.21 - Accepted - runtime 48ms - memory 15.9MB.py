class Solution:
  def countPoints(self, rings: str) -> int:
    setB, setR, setG = set(), set(), set()
    
    for i in range(len(rings)-1):
      if rings[i] == "B": setB.add(rings[i+1])
      elif rings[i] == "G": setG.add(rings[i+1])
      elif rings[i] == "R": setR.add(rings[i+1])
    
    return len(setR & setB & setG)
    