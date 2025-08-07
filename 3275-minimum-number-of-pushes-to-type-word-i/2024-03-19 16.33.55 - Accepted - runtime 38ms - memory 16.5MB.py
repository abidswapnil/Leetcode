class Solution:
    def minimumPushes(self, word: str) -> int:
      l, i = len(word), 1
      ans = 0
      while l > 0:
        ans += min(8, l)*i
        l -= min(8, l)
        i += 1
      return ans