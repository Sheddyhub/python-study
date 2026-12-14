person={
    'name':'Alex',
    'id':45678536,
    'age':22,
    'city':"kisumu"

}
print(person)
print(type(person))
#we use the key to display values
print(person['name'])
print(person['age'])
# ADD
person['state']='kenya'
print(person)


#update
person['age']=40
print(person)


#add occupation
person['occupation']='lawyer'
print(person)

#update name
person['name']='Kariuki'
print(person)
#del fanction used to delete


#dictionary method

#key()-> displays a list of all keys

print(person.keys())
#values()->displays a list of all values 
print(person.values())
#items()-> displays a list of tuples of each property
print(person.items())
#.get(key)->used to display a value
print(person.get('Age'))
#print( person['Age'])
