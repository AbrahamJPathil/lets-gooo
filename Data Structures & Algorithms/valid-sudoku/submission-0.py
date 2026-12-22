class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            currRow = board[i]
            numColl = set()
            numDetected = False
            for n in currRow:
                if n.isnumeric():
                    numDetected = True
                    currNum = int(n)
                    if currNum in numColl:
                        return False
                    numColl.add(currNum)
                    
            
            if(not numDetected):
                return False
        
        for i in range(9):
            currCol = i
            numDetected = False
            numColl = set()
            for j in range(9):
                if board[j][i].isnumeric():
                    numDetected = True
                    currNum = int(board[j][i])
                    if currNum in numColl:
                        return False
                    numColl.add(currNum)

            
            if(not numDetected):
                return False
        
        #return True

        rowUb = 3
        colUb = 3

        for i in range(9):

            isNum = False
            numColl = set()
            for i in range(rowUb):
                for j in range(colUb):
                    if board[i][j].isnumeric():
                        isNum = True
                        currNum = int(board[i][j])
                        if currNum in numColl:
                            return False
                        numColl.add(currNum)
                    
            
                if(not isNum):
                    return False
            
            rowUb = (rowUb + 3) % 9
            if(i%3 == 0):
                colUb += 3
        

        return True


    
        