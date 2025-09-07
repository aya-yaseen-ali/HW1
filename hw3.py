Text= input("enter a string")
vowels= "aeiouAEIOU"
count=0
for x in Text:
    if x in vowels:
        count+=1 


print("num of vowels:" , count)