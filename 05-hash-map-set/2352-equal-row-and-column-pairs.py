class Solution(object):
    def equalPairs(self, grid):
        count = 0
        unique = {}

        for i in range(len(grid)):
            row = tuple(grid[i])

            if row in unique:
                unique[row] += 1
            else:
                unique[row] = 1

        for i in range(len(grid)):
            column = []
            for j in range(len(grid)):
                column.append(grid[j][i])

            column = tuple(column)

            if column in unique:
                count += unique[column]

        return count