class Solution(object):
  def isAnagram(self, s, t):
    if len(s) == len(t):
      res = [0 for x in s if x in t and s.count(x) == t.count(x)]
      if len(res) == len(s):
        return True
      else: return False
    return False
s = Solution()
print(s.isAnagram(s = "anagram", t = "nagaram"))