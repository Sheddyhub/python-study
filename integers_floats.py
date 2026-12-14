num1='1000'
num2='2000'
# convert to integers
num1=int(num1)
num2=int(num2)
total=num1+num2
print(total)

num3=1243.5678
num4=int(num3)
print(num4)
num5=round(num3,2)
print(num5)


num6=566
num7=float(num6)
print(num7)
# Convert to str slice and concat
num8=str(num6)  #"566"
print(type(num8))
#56.6 "56"+'.'+'6'
num9=num8[0:2]+'.'+num8[2]
# convert to float
num9=float(num9)
print(num9)
print(type(num9))
  