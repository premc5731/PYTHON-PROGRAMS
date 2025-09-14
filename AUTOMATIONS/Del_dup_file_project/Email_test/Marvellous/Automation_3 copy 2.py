import schedule
import time
import datetime

def MySchedule():
    print("Inside myschedule function at : ",datetime.datetime.now())

def main():
    print("Inside automation script")
    print("Current time is : ",datetime.datetime.now()) # returns normal time and date

    schedule.every(20).seconds.do(MySchedule)  # myschedule is callback function

    print("Application is in waiting state")

    time.sleep(50)

if __name__ == "__main__":
    main()