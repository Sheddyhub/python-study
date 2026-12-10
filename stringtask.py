#clean up JOHn to john
full_name="  JOHn."
full_name=full_name.replace('.','')
print(full_name)
full_name=full_name.strip()
print(full_name)
full_name=full_name.lower()
print(full_name)

#A slice the below strings
text="The Dog Breed is German Shepherd"
print(len(text))
print(text[8:23])

#B slice the below strings
text="Defeats for the clinton forces, this was her moment of triumph"
print(len(text))
print(text[16:30])

#split the sentece below with a semicolon
text="The lazy dog; ran so fast; it hit the wall."

text=text.split(";")

print(text)
print(len(text))


#clean up and display full name John Doe

first_name="  Joh.n"
last_name="  Do,e"

# Clean the strings
clean_first=first_name.strip().replace(".","")
clean_last=last_name.strip().replace(",","")

#combine and display
#full_name=firtst_name+" "+last_name
full_name=f"{clean_first} {clean_last}"

print(full_name)

#MANIPULATE IT TO DISPLAY EWC


r='["E","W","C"]'
r=r.replace(',','')
r=r.replace('"','')
r=r.replace('[','')
r=r.replace(']','')
print(r)

