with open("shell.in") as f:
    n = int(f.readline())  # read the top number
    matrix_new = [list(map(int, f.readline().split())) for _ in range(n)]
for x in range(len(matrix_new)):         
    for y in range(len(matrix_new[x])):  
        matrix_new[x][y] -= 1


 # coversion due to programs 0 is first index
cases= [['s',2,3],[1,'s',3],[1,2,'s']]

points = []

for i in range(n):
    point = 0
    for j in range(len(matrix_new)):
        k = matrix_new[j][0]
        l = matrix_new[j][1]

        cases[i][k] , cases[i][l] = cases[i][l] , cases[i][k]
        ind = cases[i].index('s')
        
        if ind == matrix_new[j][2]:
            point += 1
            
    points.append(point)

answer = max(points)   

with open("shell.out", "w") as f:
    f.write(str(answer)) 
