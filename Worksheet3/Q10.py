def classify_temperature(temp):
    if temp<15:
        return "Cold"
    elif temp<=30:
        return "Moderate"
    else:
        return "Hot"
    
temp = int(input("Enter temperature: "))
print("The temp condition is: ",classify_temperature(temp))