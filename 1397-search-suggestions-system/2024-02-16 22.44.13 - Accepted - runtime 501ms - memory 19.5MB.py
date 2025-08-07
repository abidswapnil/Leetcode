class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
      products.sort()
      res = []
      for i in range(len(searchWord)):
        ans, j = [], 0
        while len(ans) < 3 and j < len(products):
          if products[j].startswith(searchWord[:i+1]):
            ans += [products[j]]
          j += 1
        res += [ans]
      
      return res