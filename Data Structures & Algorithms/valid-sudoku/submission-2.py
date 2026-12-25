class Solution:
    def hasDups(self, arr: List[str]):
        seen = []
        for a in arr:
            if a.isdigit() and a in seen:
                return True
            else:
                seen.append(a)
        return False

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # array of 9 digits and dots ? -> 
        # line
        for line in board:
            print(line)
            if self.hasDups(line):
                print("row false")
                return False
        # column 
        for i in range(0, 9): # columns
            seen = []
            for j in range(0, 9): # rowd
                if board[j][i].isdigit() and board[j][i] in seen:
                    print("column false")
                    return False
                else:
                    seen.append(board[j][i])
        # 3 X 3
        m = 0
        v = 0
        for o in range(0,3):
            v=0
            for i in range(0, 3):
                seen = []
                for j in range(0, 3):
                    for k in range(0, 3):

                        if board[j+m][k+v].isdigit() and board[j+m][k+v] in seen:
                            print("box false")
                            return False
                        else:
                            seen.append(board[j+m][k+v])
                v+=3
            m+=3
        return True
        



        
        