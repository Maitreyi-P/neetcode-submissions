class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        
        edgemap = defaultdict(list)
        visit = set()
        for u,v in edges:
            edgemap[u].append(v)
            edgemap[v].append(u)

        minheight = math.inf

        def dfs(node,parent):
            height = 0

            for nei in edgemap[node]:
                if nei != parent:
                    height = max(height, dfs(nei, node))


            return height + 1

        res = []
        for node in range(n):
            h = dfs(node,-1)
            if h == minheight:
                res.append(node)
            elif h < minheight:
                res = [node]
                minheight = h
        return res

        

