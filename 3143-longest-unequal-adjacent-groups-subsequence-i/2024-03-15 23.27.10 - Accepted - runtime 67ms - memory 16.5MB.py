class Solution:
    def getLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
      prev = groups[0]
      for i in range(1, len(groups)):
        if prev == groups[i]:
          words[i] = 0
        prev = groups[i]
        
      return [w for w in words if w]