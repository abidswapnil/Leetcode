class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
      arr = [i for i in range(1, n+1)]
      s, res = [], []
      for j in range(len(arr)):
        s.append(arr[j])
        res.append('Push')
        l = len(s)
        if s == target:
          break
        elif s[l-1] != target[l-1]:
          s.pop()
          res.append("Pop")
          
      return res