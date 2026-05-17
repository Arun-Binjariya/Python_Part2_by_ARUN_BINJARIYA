#date.today
import datetime
today=datetime.date.today()
print("Today = ",today)
#year
print("year = ",today.year)
#month
print("month = ",today.month)
#day
print("day = ",today.day)
#weekday (monday=0,sunday=6)
print("week = ",today.weekday())
#weekday (monday=1,sunday=7)
print("weekday = ",today.isoweekday())
#set date
x=datetime.date(2010,11,2)
print("x = ",x)
