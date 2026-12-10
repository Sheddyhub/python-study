#Convert a float to an integer with an inbuilt function in Python
#temp = 56.8926 to 57
num1= 56.8926
num2=round(num1)
print(num2)

#Convert the float below to give the results as follows
#temp = 56.8926 to 56.89 
num3= 56.8926
num4=round(num3,2)
print(num4)
#Convert the float below to give the results as follows
#temp = 56.8926 to 56.893 
num5= 56.8926
num6=round(num5,3)
print(num6)

#Convert the float below to give the results as follows
#temp=56.8926 to 8.926 

temp=56.8926
#conertto string
temp=str(temp)#"56.8926"
print(type(temp))
#slice
temp1=temp[3:7]
print(temp1)#8926
#concertinate to add a. btwn 8 and  and 926
temp1=temp1[0]+'.'+temp1[1:4]
#convert to a float
temp1=float(temp1)
print(temp1)

#NB: Use string  slice & concatenation, but have result as float 



#convert to 1.234
x=1234.4567

#concertinate string
x=str(x)#"1234.4567"
print(type(x))
#slice
x1=x[0:4]
print(x1)#1234
#concertinate to add a. btwn 1 and 234
x1=x1[0]+'.'+x1[1:4]
#convert to a float
x1=float(x1)
print(x1)

