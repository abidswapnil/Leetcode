class Solution:
    def findKthBit(self, n: int, k: int) -> str:
      def inverter(s):
        str2 = ""
        for c in s:
          str2 += str(1 - int(c))
        return str2
        
      def find(n):
        if n == 1:
          return "0"
        
        x = find(n-1)
        return x + "1" + inverter(x)[::-1]
        
      return find(n=n)[k-1]