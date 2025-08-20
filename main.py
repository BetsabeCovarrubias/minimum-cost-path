def minCost(matrix, rows, cols):
    temp = [[0] * cols for r in range(rows)]
    
    for i in range(rows):
        temp[i][0] = matrix[i][0]

    for i in range(1, cols):
        for j in range(rows):
            left = temp[j][i-1]
            up_left = temp[(j + 1) % rows][i-1]
            down_left = temp[(j - 1) % rows][i-1]
            temp[j][i] = matrix[j][i] + min(left, up_left, down_left)
    
    minimum = min(temp[i][cols-1] for i in range(rows))
    return minimum

if __name__ == '__main__':
    rows, cols = map(int, input().split())

    matrix = []
    #[list(input().strip()) for _ in range(size)]

    for i in range(rows):
        nums = list(map(int, input().strip().split()))
        matrix.append(nums)

print(minCost(matrix, rows, cols)) 
