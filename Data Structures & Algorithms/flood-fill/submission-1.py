class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        old_color = image[sr][sc]

        def dfs(image, sr, sc, color, old_color, visited):
            rows, cols = len(image), len(image[0])
            if min(sr, sc) < 0 or sr == rows or sc == cols or (sr, sc) in visited or image[sr][sc] != old_color:
                return
            else:
                image[sr][sc] = color
            
            visited.add((sr,sc))
            dfs(image, sr + 1, sc, color, old_color ,visited)
            dfs(image, sr - 1, sc, color, old_color ,visited)
            dfs(image, sr, sc + 1, color, old_color ,visited)
            dfs(image, sr, sc - 1, color, old_color ,visited)
            visited.remove((sr,sc))
            return
        
        dfs(image, sr, sc, color, old_color, set())
        return image
