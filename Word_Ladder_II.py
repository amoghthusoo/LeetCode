from collections import deque, defaultdict
class Solution:

    def __init__(self):
        self.adj_list = dict()

    def differs_by_one(self, s1, s2) -> bool:

        cnt = 0
        for i, ch in enumerate(s1):
            if(s1[i] != s2[i]):
                cnt += 1

            if(cnt > 1):
                return False

        return True if cnt == 1 else False

    def bfs(self, src, target):

        parents = defaultdict(list)

        queue = deque()
        queue.append(src)
        visited = set()
        visited.add(src)

        while(queue):

            n = len(queue)
            level_visited = set()
            for _ in range(n):
                
                popped = queue.popleft()

                for adj_node in self.adj_list[popped]:
                    if(adj_node not in visited):
                        parents[adj_node].append(popped)

                        if(adj_node not in level_visited):
                            queue.append(adj_node)
                            level_visited.add(adj_node)

            if(target in level_visited):
                break
            
            visited.update(level_visited)

        if(target not in parents):
            return []

        return parents

    def construct_path(self, beginWord, endWord, parents):


        def backtrack(src, target, parents, stack, paths):

            if(target == src):
                paths.append(stack.copy()[::-1])
                return

            for parent in parents[target]:
                stack.append(parent)
                backtrack(src, parent, parents, stack, paths)
                stack.pop()

        paths = []
        stack = [endWord]
        backtrack(beginWord, endWord, parents, stack, paths)
        return paths

        
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:

        
        self.adj_list[beginWord] = set()

        for word in wordList:
            self.adj_list[word] = set()

        for word in wordList:
            if(self.differs_by_one(beginWord, word)):
                self.adj_list[beginWord].add(word)
                self.adj_list[word].add(beginWord)


        for i in range(len(wordList)):
            for j in range(i + 1, len(wordList)):

                if(self.differs_by_one(wordList[i], wordList[j])):
                    self.adj_list[wordList[i]].add(wordList[j])
                    self.adj_list[wordList[j]].add(wordList[i])

        parents = self.bfs(beginWord, endWord)

        if(not parents):
            return []

        return self.construct_path(beginWord, endWord, parents)
    
        


beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
obj = Solution()
result = obj.findLadders(beginWord, endWord, wordList)
print(result)