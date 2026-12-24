class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        e = set()

        for email in emails:
            local_name = ""
            domain_name = ""
            curr = ""
            local = True
            stop = True

            for char in email:
                if local and char == ".":
                    continue
                elif local and char == "+" and stop:
                    local_name = curr #done
                    stop = False
                elif local and char == "@":
                    if (not local_name):
                        local_name = curr
                    curr = ""
                    local = False
                else:
                    curr += char
            
            domain_name = curr
            e.add((local_name, domain_name))
        #print(e)
        
        return len(e)



