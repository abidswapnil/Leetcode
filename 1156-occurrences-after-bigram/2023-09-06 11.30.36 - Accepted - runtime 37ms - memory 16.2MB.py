from typing import List


class Solution:
  def findOcurrences(self, text: str, first: str, second: str) -> List[str]:
    
    output = []
    
    listed = text.split()
    for i in range(len(listed)-2):
      if listed[i] == first and listed[i+1] == second:
        output.append(listed[i+2])
      
    return output

s = Solution()
print(s.findOcurrences(text = "we will we will rock you", first = "we", second = "will"))