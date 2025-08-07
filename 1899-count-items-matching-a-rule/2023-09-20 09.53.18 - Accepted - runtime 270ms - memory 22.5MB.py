class Solution:
  def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
    c = 0
    for item in items:
      type, color, name = item
      if ruleKey == "type" and ruleValue == type:
        c +=1
      elif ruleKey == "color" and ruleValue == color:
        c +=1
      elif  ruleKey == "name" and ruleValue == name:
        c +=1
    return c
    
  
s = Solution()
print(s.countMatches(items = [["phone","blue","pixel"],["computer","silver","phone"],["phone","gold","iphone"]], ruleKey = "type", ruleValue = "phone"))
