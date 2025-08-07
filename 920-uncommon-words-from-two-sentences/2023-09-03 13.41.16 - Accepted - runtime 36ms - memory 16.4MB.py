class Solution:
  def uncommonFromSentences(self, s1: str, s2: str):

    stack = []
    for c1 in s1.split():
      if c1 not in s2.split() and s1.split().count(c1) == 1:
        stack.append(c1)
        
    for c2 in s2.split():
      if c2 not in s1.split() and s2.split().count(c2) == 1:
        stack.append(c2)
        
    return stack
    

s = Solution()
print(s.uncommonFromSentences( s1 ="op vu kux dn jsenj hbdez hbdez nbenh z op dxmqd op", s2 ="kux wnx wnx wbi jsenj nlgfn vu f vu fvxas dn op tb"))