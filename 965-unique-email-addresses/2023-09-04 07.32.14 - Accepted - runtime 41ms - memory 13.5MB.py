class Solution(object):
  def numUniqueEmails(self, emails):
    
    email_list = []
    splitted = [email.split('@') for email in emails]
    
    for email in splitted:
      local, domain = email
      modified = local.replace('.','').split('+')
      sent = modified[0]
      
      email_list.append(sent+'@'+domain)
      
    return len(set(email_list))
      
  
s = Solution()
print(s.numUniqueEmails(emails = ["a@leetcode.com","b@leetcode.com","c@leetcode.com"]))