class Solution(object):
    def spiralOrder(self, matrix):
        spiral =[]
        top=0
        down = len(matrix)-1
        left=0
        right = len(matrix[0])-1
        while top <= down and left<=right:
            for i in range(left,right+1):
                spiral.append(matrix[top][i])
            top+=1
            for i in range(top,down+1):
                spiral.append(matrix[i][right])
            right -= 1
            if top<=down and left<=right:
                for j in range(right,left-1,-1):
                    spiral.append(matrix[down][j])
                down -=1
                for k in range(down,top-1,-1):
                    spiral.append(matrix[k][left])
                left +=1
        return spiral
            