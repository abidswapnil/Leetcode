class Solution:
    def minSetSize(self, arr: List[int]) -> int:
      l, res, ln = len(arr)//2, 0, 0
      dic = defaultdict(int)

      for n in arr: dic[n] += 1
      s = sorted(dic.values(), reverse=True)
      
      for j in s:
        ln += j
        res += 1
        if ln >= l:break
        
      return res