from collections import deque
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

        visited = set()
        visited.add(src)
        queue = deque()
        queue.append(src)

        level = 0
        while(queue):

            n = len(queue)

            for _ in range(n):
                popped = queue.popleft()
                if(popped == target):
                    return level + 1

                for adj_node in self.adj_list[popped]:
                    if(adj_node not in visited):
                        queue.append(adj_node)
                        visited.add(adj_node)

            level += 1

        return 0


    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:

        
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

        dist = self.bfs(beginWord, endWord)
        return dist
        


beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log"]
obj = Solution()
result = obj.ladderLength(beginWord, endWord, wordList)
print(result)


########################################################################################################333


from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:

        wordList = set(wordList)
        if(endWord not in wordList):
            return 0
        queue = deque()
        queue.append((beginWord, 1))
        while(queue):

            popped, level = queue.popleft()
            if(popped == endWord):
                return level

            else:

                for i in range(len(popped)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if(ch == popped[i]):
                            continue

                        new_word = popped[:i] + ch + popped[i + 1:]
                        if(new_word in wordList):
                            queue.append((new_word, level + 1))
                            wordList.remove(new_word)

        return 0