class Solution:
    def minTimeToType(self, word: str) -> int:
      map = {chr(i+96):i for i in range(1, 27)}
      
      prev = 'a'
      ans = len(word)
      
      for j in range(len(word)):
        gap = abs(map[word[j]] - map[prev])
        ans += min(gap, 26-gap)
        prev = word[j]
      
      return ans