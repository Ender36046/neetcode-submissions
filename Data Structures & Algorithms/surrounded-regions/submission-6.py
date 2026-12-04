class Solution:
    def solve(self, board: List[List[str]]) -> None:
        nodeSeen = {}

        def bfs(node):
            if not nodeSeen.get(node,False):
                queue = deque()
                queue.append(node)

                cachedNodes = []
                replace = True

                while queue:
                    currNode = queue.popleft()
                    row = currNode[0]
                    col = currNode[1]
                    if (not nodeSeen.get(currNode,False) and board[row][col] == "O"):
                        if replace:
                            cachedNodes.append(currNode)

                        if(row == 0 or col == 0 or row == len(board)-1 or col == len(board[0])-1):
                            replace = False
                        if col > 0 and not nodeSeen.get((row,col-1),False):
                            queue.append((row,col-1))
                        if row > 0 and not nodeSeen.get((row -1, col),False):
                            queue.append((row -1, col))
                        if col < len(board[0])-1 and not nodeSeen.get((row, col+1),False):
                            queue.append((row, col+1))
                        if row < len(board)-1 and not nodeSeen.get((row+1, col),False):
                            queue.append((row+1, col))
                    nodeSeen[currNode] = True

                if replace:
                    for row, col in cachedNodes:
                        board[row][col] = "X"
                        

        for i in range(len(board)):
            for j in range(len(board[0])):
                bfs((i,j))