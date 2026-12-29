class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        visted = set()
        cycle = set()
        res = []
        preMap = {i:[] for i in range(numCourses)}

        for crs, src in prerequisites:
            preMap[crs].append(src)

        def dfs(crs):
            if crs in cycle:
                return False
        
            if crs in visted:
                return True
            
            cycle.add(crs)

            for nei in preMap[crs]:
                if not dfs(nei):
                    return False
            
            cycle.remove(crs)
            visted.add(crs)
            res.append(crs)

            return True
        

        for crs in range(numCourses):
            if not dfs(crs):
                return [] 
        
        return res

