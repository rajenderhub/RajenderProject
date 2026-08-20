#program to print the pattern
r=int(input("Enter the number of rows:"))
c=int(input("Enter the number of coloums:"))
for i in range(1,r+1):
    for j in range(1,c+1):
        print('*',end="  ")
    print()