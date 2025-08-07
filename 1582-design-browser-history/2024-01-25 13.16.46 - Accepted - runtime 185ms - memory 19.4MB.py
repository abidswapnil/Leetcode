class BrowserHistory:
  
  def __init__(self, homepage: str):
    self.homepage = [homepage]
    self.curr = 0
    self.lenn = 1
  
  def visit(self, url: str) -> None:
    self.homepage.insert(self.curr+1, url)
    self.curr += 1
    self.lenn = self.curr + 1

  
  def back(self, steps: int) -> str:
    self.curr -= min(steps, self.curr)
    return self.homepage[self.curr]
  
  def forward(self, steps: int) -> str:
    self.curr += min(steps, abs(self.lenn-self.curr-1))
    return self.homepage[self.curr]


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)