class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        q = deque([(self.root, 0)])

        while q:
            curr, i = q.popleft() #curr TrieNode, position

            while i < len(word):
                c = word[i]
                #print("Step", i, c)
                if c == ".":
                    for child in curr.children:
                        #print(i, child)
                        q.append((curr.children[child], i + 1))
                    break
                else:
                    if c not in curr.children:
                        break
                    curr = curr.children[c]
                i += 1
            if i == len(word) and curr.endOfWord == True:
                return True
        return False
            
            

        