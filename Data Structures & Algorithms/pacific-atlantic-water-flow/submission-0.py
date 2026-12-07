class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        cellSeen = {}
        cellOceans = {}
        ans = []

        def bfs(cell):
            queue = deque()
            queue.append(cell)

            while queue:
                curr = queue.popleft()
                print(curr)
                row = curr[0]
                col = curr[1]
                currHeight = heights[row][col]
                if cellSeen.get(curr, False) == False:
                    cellOceans[curr] = cellOceans.get(curr,0)+1

                    if row > 0 and heights[row-1][col] >= currHeight:
                        queue.append((row-1,col))

                    if row < len(heights)-1 and heights[row+1][col] >= currHeight:
                        queue.append((row+1,col))

                    if col < len(heights[0])-1 and heights[row][col+1] >= currHeight:
                        queue.append((row,col+1))
                        
                    if col > 0 and heights[row][col-1] >= currHeight:
                        queue.append((row,col-1))
                    cellSeen[curr] = True

        for i in range(len(heights)):
            bfs((i,0))

        for i in range(len(heights[0])):
            bfs((0,i))

        cellSeen = {}

        for i in range(len(heights)):
            bfs((i, len(heights[0])-1))

        for i in range(len(heights[0])):
            bfs((len(heights)-1, i))

        for key in cellOceans.keys():
            if cellOceans[key] == 2:
                ans.append([key[0],key[1]])

        return ans
