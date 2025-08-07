class Solution:
    def findKthBit(self, n: int, k: int) -> str:
      def inverter(s):
        inv = ""
        for c in s:
          if c == "1": inv += "0"
          else: inv += "1"
        return inv  
        
      def find(n):
        if n == 1:
          return "0"
        
        return find(n-1) + "1" + inverter(find(n-1))[::-1]
        
      return find(n=n)[k-1]