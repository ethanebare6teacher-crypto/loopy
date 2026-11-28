row = int(input("Number of rows"))
for i in range(1, row+1):
    for j in range(i):
        print("*", end=' ')
    print()
    

num = int(input("Enter any number:"))
total = 0
count = 1
while (count < num):
    total = total + count
    count += 1  
    
print(total)      