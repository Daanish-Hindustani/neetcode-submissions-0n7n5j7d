class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        cycle = set()
        visited = set()
        preMap = {i:[] for i in range(numCourses)}
        for crs, src in prerequisites:
            preMap[crs].append(src)

        output = []

        def dfs(crs):
            if crs in cycle:
                return False
            
            if crs in visited:
                return True
            
            cycle.add(crs)

            for nei in preMap[crs]:
                if not dfs(nei):
                    return False
            
            cycle.remove(crs)
            visited.add(src)
            output.append(crs)
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return []
        
        return output
            
