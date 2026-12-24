class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in set(wordList):
            return 0
        allWords = [beginWord, endWord] + wordList
        n = len(allWords)
        adj = [[] for _ in range(n)]

        for i in range(n):
            word1 = allWords[i]
            for j in range(n):
                word2 = allWords[j]
                
                total = 0
                for char1, char2 in zip(word1, word2):
                    total += (char1 == char2)
                if total == len(word1) - 1:
                    adj[i].append(j)

        print(adj)
        q = deque([(0, 1)])
        visited = set()
        while q:
            node, steps = q.popleft()
            visited.add(node)
            print(allWords[node], steps)
            if node == 1:
                return steps

            for negb in adj[node]:
                if negb not in visited:
                    q.append((negb, steps + 1))
            
            
        
        
        return 0
            