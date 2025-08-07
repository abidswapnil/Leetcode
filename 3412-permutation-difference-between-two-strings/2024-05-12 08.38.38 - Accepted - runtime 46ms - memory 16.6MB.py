class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
      T = defaultdict()
      for i in range(len(t)):
        T[t[i]] =i

      ans = 0
      for i in range(len(s)):
        ans += abs(i - T[s[i]])

      return ans