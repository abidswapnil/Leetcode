class Solution:
    def countAnagrams(self, s: str) -> int:
      res = 1
      for wrd in s.split():
        c, x = Counter(wrd), 1
        for k,v in c.items(): x *= math.factorial(v)
        res *= math.factorial(len(wrd))//x
      
      return res%(10**9+7)
          