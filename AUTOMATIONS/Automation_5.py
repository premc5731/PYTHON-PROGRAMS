import schedule
import time
import datetime

def MySchedule():
    print("Inside myschedule function at : ",datetime.datetime.now())

def MyScheduleX():
    print("Inside MyscheduleX function at : ",datetime.datetime.now())

def main():
    print("Inside automation script")
    print("Current time is : ",datetime.datetime.now()) # returns normal time and date

    # schedule.every(20).seconds.do(MySchedule)  # myschedule is callback function

    schedule.every(1).minutes.do(MyScheduleX)

    schedule.every(1).hour.do(MyScheduleX)

    print("Application is in waiting state")

    while(True):
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()


