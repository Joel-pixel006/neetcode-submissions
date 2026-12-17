class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)#row
        n = len(matrix[0])#column
        t = m*n
        l=0
        h=t-1
        while l<=h:
            mid=(l+h)//2
            i=mid//n#quo
            j=mid%n#remaoinder
            mid_num=matrix[i][j]
            if target == mid_num:
                return True
            elif  target > mid_num:
                l=mid+1
            else:
                h=mid-1

        return False  