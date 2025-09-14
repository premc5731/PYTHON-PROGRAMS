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

    while(True):
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()


# here myschedule should take lessthan 20 seconds to complete 
# otherwise it will be logically error 
# because if it is more than 20 then again at next call after 20 # # seconds still first function call is in working so it is error