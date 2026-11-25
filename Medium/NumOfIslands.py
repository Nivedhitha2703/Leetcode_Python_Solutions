class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == '1':
                    count += 1
                    stack = [(r, c)]

                    grid[r][c] = '0'

                    while stack:
                        x, y = stack.pop()

                        directions = [
                            (0, 1),
                            (0, -1),
                            (1, 0),
                            (-1, 0)
                        ]

                        for dx, dy in directions:
                            nx = x + dx
                            ny = y + dy

                            if (0 <= nx < rows and
                                0 <= ny < cols and
                                grid[nx][ny] == '1'):

                                grid[nx][ny] = '0'
                                stack.append((nx, ny))

        return count
