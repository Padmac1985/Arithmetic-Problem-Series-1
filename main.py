n = int(input("Enter a number: "))


c = [0,1]

for i in range(n-1):
    
   num = c[i] + c[i+1]
   
   c.append(num)
   
   
print(*c)
    
