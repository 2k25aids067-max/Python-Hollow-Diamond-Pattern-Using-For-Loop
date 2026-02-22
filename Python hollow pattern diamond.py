a=int(input("Enter a num:"))
#FOR HOLLOW PYRAMID PATTERN
"""
for i in range(1,a+1):
   print()
   for j in range(1,2*a):
    if i==a or i+j==a+1 or j-i==a-1:
      print("*",end=" ")
    else:
      print(" ",end=" ")
   """
   #FOR HOLLOW INVERSE PYRAMID PATTERN
"""
for i in range(1,a+1):
    print()
    for j in range(1,2*a):
        if (i==1 and j%2!=0) or i==j or i+j==a*2 :#first the stars are print in odd coloumn so i==1 and coloumn%2!=0
          #so,in left angle to print stars i==j row=coloumn means row value and coloumn equal
          #For right angle to print stars i+j==a*2,1st row + 9th coloumn =10 
            print("*",end='')
        else:
            print(" ",end='')
              """
# FOR HOLLOW DIAMOND PATTERN

for i in range(1,a):
   print()
   for j in range(1,2*a):
    if i+j==a+1 or j-i==a-1:
      print("*",end=" ")
    else:
      print(" ",end=" ")

for i in range(1,a+1):
    print()
    for j in range(1,2*a):
        if i==j or i+j==a*2 :#first the stars are print in odd coloumn so i==1 and coloumn%2!=0
          #so,in left angle to print stars i==j row=coloumn means row value and coloumn equal
          #For right angle to print stars i+j==a*2,1st row + 9th coloumn =10 
            print("*",end=' ')
        else:
            print(" ",end=' ')      