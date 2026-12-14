fruits={'mango','apple','strawberry','oranges','banana','apple'}
print(fruits)
print(type(fruits))
print('oranges' in fruits)

      #set methods are functions inside class set
# .add(x
fruits.add('lemon')
print(fruits)

# update([iterable])
fruits.update(['Cherry','Grapes'])
#remove(items)
fruits.remove('apple')
print(fruits)
#discared (item)
#.clear()
fruits.clear()
print(fruits)




days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}


print(days)

#1 Remove friday and sunday from the set using methods.
days.remove('friday')
days.remove('sunday')
print(days)


#2Add them back to the set
days.update(['friday','sunday'])
print(days)
