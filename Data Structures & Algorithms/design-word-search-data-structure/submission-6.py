class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for char in word:
            curr = curr.children[char] #using a default self creates the missing TrieNodes
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        def dfs(i, root):
            curr = root
            for j in range(i, len(word)):
                if word[j] == ".":
                    for newRoot in curr.children.values():
                        if dfs(j + 1, newRoot):
                            return True
                    return False
                elif word[j] not in curr.children:
                    return False
                else:
                    curr = curr.children[word[j]]
            
            return curr.endOfWord == True
        
        return dfs(0, self.root)
                    