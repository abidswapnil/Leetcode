class Solution:
  def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
    con1, con2 = '', ''
    for i in word1:
      con1 +=i
    
    for j in word2:
      con2 +=j
  
    return con1 == con2

s = Solution()
print(s.arrayStringsAreEqual( word1 = ["a", "cb"], word2 = ["abc"]))