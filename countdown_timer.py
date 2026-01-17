import time

def countdown_timer(seconds):
    while seconds>0:
        mins, secs=divmod(seconds,60)
        hours, mins=divmod(mins,60)
        timer=f"{hours:02d}:{mins:02d}:{secs:02d}"
        print(timer,end="\r")
        time.sleep(1)
        seconds-=1

        print("00:00:00")
        print(" Times up!")

print("==Countdown Timer===")
t=int(input("Enter time in seconds:"))

countdown_timer(t)