class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = [1] * (rowIndex + 1)
        
        for i in range(1, rowIndex):
            # Traverse backwards so we don't overwrite values still needed
            for j in range(i, 0, -1):
                row[j] += row[j - 1]
                
        return row
        