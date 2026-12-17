# if else statement
if 20>50:
    print('20 is greater')
else:
    print('20 is less than')


password="Admin12"
correct_password='Admin123'

if correct_password==password:
    print('Access granted')
else:
    print('Access denied')

    #check if a variable temperature is above 30 print too hot oyherwise print normal temperature

    temperature=40
    if temperature>30:
        print('Too hot')

    else:
        print('Normal Temperature')


#if elif else
#Age above 60 old if
#Age above 25 Adult elif
#Age above 14 Teenager elf
#other wise a child   else


age=80
if age>60:
    print("old")
elif age>25:
    print('Adult')
elif age>14:
    print('Teenegers')
else:
    print('child')


#check if variable temperature is above 40 print too hot, temperature above 25 print normal temperature, temperature above 15 print warm temperature otherwise cold temperature

temperature=60
if temperature>40:
    print('Too hot')
elif temperature>25:
    print('normal temperature')
elif temperature>15:
    print('normal temperature')
else:
    print('cold temperature')
    


