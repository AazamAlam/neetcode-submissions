class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        emailsall = set()
        for email in emails:
            temp = email.split("@");

            emailsall.add((temp[0].replace('.', '').split("+")[0], temp[1]))
        
        print(emailsall)
        return len(emailsall)
