class Solution:
  def maxRepeating(self, sequence: str, word: str) -> int:
    
    repeated = word
    k = 0
    
    while repeated in sequence:
      k +=1
      if repeated not in sequence:
        break
      repeated +=word
    return k

s = Solution()
print(s.maxRepeating(sequence = "ababc", word = "ab"))
