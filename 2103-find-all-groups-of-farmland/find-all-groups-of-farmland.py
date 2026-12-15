class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        visited = [[False] * n for _ in range(m)]
        result = []

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1 and not visited[i][j]:

                    stack = [(i, j)]
                    visited[i][j] = True

                    bottom, right = i, j

                    while stack:
                        r, c = stack.pop()

                        bottom = max(bottom, r)
                        right = max(right, c)

                        for dr, dc in directions:
                            nr, nc = r + dr, c + dc

                            if (0 <= nr < m and
                                0 <= nc < n and
                                land[nr][nc] == 1 and
                                not visited[nr][nc]):

                                visited[nr][nc] = True
                                stack.append((nr, nc))

                    result.append([i, j, bottom, right])

        return result