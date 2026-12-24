import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []

        for point in points:
            distance = math.sqrt(point[0]**2 + point[1]**2)
            distances.append([distance, point])

        distances.sort(key=lambda x: x[0])

        k_distances = []

        for i in range(k):
            k_distances.append(distances[i][1])

        return k_distances
        
        