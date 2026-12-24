class PrefixTree:
    def __init__(self):
        self.root = {}

    # {d : {o:    {g: {0: 0}, 0: 0}  }} for dog and do

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr:
                curr[char] = {}
            curr = curr[char]
        
        curr[0] = 0 #end marker
        #print(self.root)

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char not in curr:
                return False
            curr = curr[char]
        
        return 0 in curr #end of word found

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char not in curr:
                return False
            curr = curr[char]
        return True
        
        