class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        newPoints = []
        for i in range(len(points)):
            distance = math.sqrt(points[i][0]**2 + points[i][1]**2)
            heapq.heappush_max(newPoints,(distance, i))
            while len(newPoints) > k:
                heapq.heappop_max(newPoints)

        returnedPoints = []
        for i in newPoints:
            returnedPoints.append(points[i[1]])

        return returnedPoints