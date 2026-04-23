def fare_calculation(km,vehicleType,hour):
    rates={'Economy':10,'Premium':18,'SUV':25}
    
    if vehicleType not in rates:
        return f"Service not Available: '{vehicleType}' is not a valid vehicle type."

    baseFare=rates[vehicleType]*km
    if hour<=20 and hour>=17:
        surge=1.5
    else:
        surge=1.0
    totalFare=baseFare*surge
    return baseFare,surge,totalFare

def main():
    print("Welcome to CityCab FareCalc")
    
    try:
        km=float(input("Enter Distance in km: "))
        vehicleType=input("Enter Vehicle Type (Economy,Premium,SUV): ")
        hour=int(input("Enter Hour of the Day (0-23): "))
        if not (0<=hour<=23):
            print("Invalid hour.Please enter a value between 0 and 23.")
            return
        fareResult=fare_calculation(km,vehicleType,hour)
        if not isinstance(fareResult,tuple):
            print(fareResult)
            return
        baseFare,surge,totalFare=fareResult
        print("\n" + '='*30)
        print("           PRICE RECEIPT")
        print('='*30)
        print("Fare Details: ")
        print(f"Vehicle Type: {vehicleType}")
        print(f"Distance: {km} km")
        print(f"Base Fare: Rs.{baseFare:.2f}")
        print(f"Surge Multiplier: {surge}x {'(Peak Hours)' if surge>1 else '(Normal)'}")
        print(f"Total Fare: Rs.{totalFare:.2f}")
        print('='*30)
    except ValueError:
        print("Invalid input. Please enter numeric values for distance and hour.")
if __name__=="__main__":
    main()