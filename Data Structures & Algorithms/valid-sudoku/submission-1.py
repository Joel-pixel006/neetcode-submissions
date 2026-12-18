class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        #rows validate
        for i in range(9):#will look each row
            s=set()#uniquely for each row to check no duplicates
            for j in range(9):
                item= board[i][j]#i and j means row and column like i first row and j is like colmn like 2,3,4
                if item  in s:
                    return False
                elif item != '.':
                    s.add(item)
        #column validate
        for i in range(9):#will look each row
            s=set()#uniquely for each duplicates to check no duplicates
            for j in range(9):
                item= board[j][i]#here its reverse 
                if item  in s:
                    return False
                elif item != '.':
                    s.add(item)
        #3*3 grid
        s=[(0,0),(0,3),(0,6),
        (3,0),(3,3),(3,6),
        (6,0),(6,3),(6,6)
        ]
        for i,j in s:
            sw=set()
            for row in range(i,i+3):#checks the elemt with front 3 
                for column in range(j,j+3):#checks down 3 column
                    item=board[row][column]
                    if item in sw:
                        return False
                    elif item != ".":
                        sw.add(item)
        return True 

        
        