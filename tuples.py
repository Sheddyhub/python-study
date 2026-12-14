fruits=('Apple','pineapples','Guava','grapes','Banana')

print(fruits)
print(type(fruits))
print(fruits[3])
print(fruits[1:4])

#Convert to list using list ()

fruits=list(fruits)
print(type(fruits))

#Modifying
fruits[4]='lemon'
print(fruits)


#convert to a tuple using the tuple()
frutis=tuple(fruits)
print(type(fruits))
print(fruits)

# Add watermelon at the end 
 #convert to list using the list function()
fruits=list(fruits)
fruits.append('watermelon')
fruit=tuple(fruits)
print(fruits)




# days of the week
days=("monday","tuesday","wednesday","thursday","friday","saturday","sunday")

#1find wednesday using and index
print(days[2])

#2using a function find the leng of the tuple
print(len(days))

#3replace thursday with thur
days=list(days)
days[3]='thur'
days=tuple(days)
print(days)