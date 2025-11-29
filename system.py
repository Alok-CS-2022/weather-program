while True:
    try:
        temperature = float(input("Enter temperature in °C: "))
        if temperature < 10:
            print(f"{temperature}°C: Cold - Bundle up!")
        elif 10 <= temperature <= 25:
            print(f"{temperature}°C: Mild - Pleasant weather")
        else:
            print(f"{temperature}°C: Hot - Stay cool!")
            
    except ValueError:
        print("Please enter a valid number")
        
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            exit()
        else:
            print("Invalid input")