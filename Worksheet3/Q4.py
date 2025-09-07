def count(str):
    upper = 0
    lower = 0
    for i in str:
        if i.isupper():
            upper+=1
        elif i.islower():
            lower+=1
    dictionary = {"Uppercase": upper,"Lowercase": lower}
    print(dictionary)

str = input("Enter string: ")
count(str)