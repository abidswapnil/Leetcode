class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
      c = 0
      for l in s:
        if l == letter: c +=1
      
      return (c*100)//len(s)