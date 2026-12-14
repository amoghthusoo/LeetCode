from collections import deque
class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        
        adj_list = dict()


        for i in range(len(words) - 1):

            x = words[i]
            y = words[i + 1]

            j = 0
            while(j < len(x) and j < len(y)):

                if(x.find(y) == 0 and x != y):
                    return False

                if(x[j] != y[j]):

                    if(x[j] not in adj_list):
                        adj_list[x[j]] = {y[j]}
                    else:
                        adj_list[x[j]].add(y[j])
                    
                    break
                j += 1

        nodes = set()

        for node, adj_nodes in adj_list.items():
            nodes.add(node)
            nodes.update(adj_nodes)

        for node in nodes:
            if(node not in adj_list):
                adj_list[node] = set()

        indegs = dict()
        for node in nodes:
            indegs[node] = 0

        for node, adj_nodes in adj_list.items():
            for adj_node in adj_nodes:
                indegs[adj_node] += 1


        queue = deque()
        for node, indeg in indegs.items():
            if(indeg == 0):
                queue.append(node)

        seq = ""
        while(queue):

            popped = queue.pop()
            seq += popped

            for adj_node in adj_list[popped]:
                indegs[adj_node] -= 1
                if(indegs[adj_node] == 0):
                    queue.append(adj_node)

        if(len(seq) != len(nodes)):
            return False

        comp_seq = ""
        for ch in order:
            if(ch in seq):
                comp_seq += ch

        if(seq == comp_seq):
            return True

        return False




words = ["apple", "app"]
order = "abcdefghijklmnopqrstuvwxyz"
obj = Solution()
result = obj.isAlienSorted(words, order)
print(result)
