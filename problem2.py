d = int(input("Enter a degree : "))
r = input("What do you recognize this degree as(Celsius,Fahrenheit or Kelvin) :  ").capitalize()
c = input("What do you want to convert it to? :  ").capitalize()
def converter():
    if r == "Celsius" and c == "Fahrenheit":
        print(f"{d}°C converted to fahrenheit is: {(d*9/5)+32}°F")
    elif r == "Fahrenheit" and c == "Celsius":
        print(f"{d}°F converted to celsius is: {(d - 32)*5/9}°C")
    elif r == "Kelvin" and c == "Celsius":
      print(f"{d}°K converted to celsius is:{d - 273.15}°C")
    elif r == "Kelvin" and c == "Fahrenheit":
        print(f"{d}°K converted to fahrenheit is : {(d-273.15)*9/5+32}°F")
    elif r == "Celsius" and c == "Kelvin":
        print(f"{d}°C converted to kelvin is : {d+273.15}°K")
    elif r == "Fahrenheit" and c == "Kelvin":
        print(f"{d}°F converted to kelvin is : {(d - 32) * 5/9 + 273.15}°K")
    else:
        print("Invalid operation")

converter()

#Thanks for viewing
