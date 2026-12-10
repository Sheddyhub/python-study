first_name="sheddy"
second_name="mugambi"

full_name=first_name+" "+second_name
print(full_name)
print(type(first_name))

my_name=  "Techcamp kenya"
print(my_name[7])

#display K
print(my_name[-5])

# slicing[start_index:end_index+1]
#Tech
print(my_name[0:4])

#Kenya
print(my_name[9:14])

#camp
print(my_name[4:8])

print(len(my_name))


text="I am a student"
print(text.upper())
print(text)

text=(text.split())

email="dondishe4@gmail.com"

email=email.split("@")

print(email)



full_name="      tecHCaMP  keNYa    "
#cleanup to "Techcamp Kenya"

full_name=full_name.strip()
print(full_name)
print(full_name.title())

text5="Python Programming"
print(text5.find("P",1))