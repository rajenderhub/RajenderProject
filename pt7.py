#program to print the floyid triangle
r=int(input("Enter the number of rows:"))
num = 1
for i in range(0,r+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num += 1
    print()