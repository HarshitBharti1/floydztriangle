#take input
rows = int(input("Please enter the number of total rows: "))
number = 1

print("Floydz triangle")
#outer loop for my rows
for i in range(1, rows + 1):
    #inner loop for my rows
    for j in range(1, i + 1):
        #display result
        print(number, end='  ')
        number = number + 1
    print()