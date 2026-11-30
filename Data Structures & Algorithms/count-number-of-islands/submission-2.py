class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1":
                    self.destroy(grid, i, j)
                    islands += 1
        return islands

    def destroy(self, grid, i, j):
        if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]):
            return
        if grid[i][j] == "0":
            return
        grid[i][j] = "0"
        self.destroy(grid, i + 1, j)
        self.destroy(grid, i - 1, j)
        self.destroy(grid, i, j - 1)
        self.destroy(grid, i, j + 1)
        