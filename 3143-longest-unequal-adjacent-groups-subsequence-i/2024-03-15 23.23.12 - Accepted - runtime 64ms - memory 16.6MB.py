class Solution:
    def getLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
      prev = groups[0]
      ans = [words[0]]
      for i in range(1, len(words)):
        if prev != groups[i]:
          ans += [words[i]]
        prev = groups[i]
        
      return ans