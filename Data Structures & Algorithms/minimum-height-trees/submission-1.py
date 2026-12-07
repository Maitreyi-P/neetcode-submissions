class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        
        #optimal

        if n == 1:
            return [0]

        edgemap = defaultdict(list)
        for u,v in edges:
            edgemap[u].append(v)
            edgemap[v].append(u)

        edgecount = {}
        leaves = deque()

        for node, nei in edgemap.items():
            edgecount[node] = len(nei)
            if  len(nei) == 1:
                leaves.append(node)

        while leaves:
            if n <= 2:
                return list(leaves)
            for i in range(len(leaves)):
                node = leaves.popleft()
                n -= 1
                for nei in edgemap[node]:
                    edgecount[nei] -= 1
                    if edgecount[nei] == 1:
                        leaves.append(nei)

        return list(leaves)
                