def main():
    time = input("What time is it? ")
    time_convert = convert(time)

    if time_convert >= 7 and time_convert <= 8:
        print("breakfast time")
    elif time_convert >= 12 and time_convert <= 13:
        print("lunch time")
    elif time_convert >= 18 and time_convert <= 19:
        print("dinner time")
        
def convert(time):
    time = time.split(":")

    time[0] = int(time[0])
    time[1] = int(time[1]) / 60

    return time[0] + time[1]

if __name__ == "__main__":
    main()
