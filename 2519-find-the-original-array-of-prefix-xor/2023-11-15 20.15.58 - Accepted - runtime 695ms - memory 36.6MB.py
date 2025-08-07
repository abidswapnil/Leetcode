class Solution:
    def findArray(self, pref: List[int]) -> List[int]:
      tmp= pref[0]
      res = [tmp]
      for i in range(1, len(pref)):
        res.append(tmp^pref[i])
        tmp = pref[i]
        
      return res