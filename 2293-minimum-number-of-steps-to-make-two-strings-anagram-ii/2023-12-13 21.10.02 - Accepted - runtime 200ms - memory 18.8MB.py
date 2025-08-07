class Solution:
    def minSteps(self, s: str, t: str) -> int:
      S = Counter(s)
      T = Counter(t)
      
      steps = 0
      
      for i in S:
        steps += max(S[i], T[i]) - T[i]
        
      for j in T:
        steps += max(S[j], T[j]) - S[j]
      
      return steps