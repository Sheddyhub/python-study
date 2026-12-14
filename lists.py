fruits=['Banana','Apple','Mango','Pineapple','Grapes']

print(fruits)
print(type(fruits))

#ordered
print(fruits[2])


#Slicing[start_index:end_index+1]
print(fruits[1:3])

#display 'Mango','Pi,neapple','Grapes'

print(fruits[2:5])


#updating items in a list

fruits[2]='oranges'
print(fruits)

# counting the number of items in a list

print(len(fruits))

#in   is used to check for the membership of the return boolean

print('Apple' in fruits)

numbers=[10,20,30,40,50]

numbers.append(70)
numbers.insert(1,60)


#numbers.remove(20)
#numbers.pop(2)
numbers.pop()
print(numbers)


#Display mary
my_list=["Alex","Mike",[10,20,['Apple','Mango',['Jane','Mary']],30],True,False]

print(my_list[2])
print(my_list[2][2][2][1])
print(my_list)



