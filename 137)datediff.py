import datetime
today = datetime.date.today()
print(today)
t_delta = datetime.timedelta(days=17)
print("date after 17 days:",today + t_delta)
print("date before 17 days:",today - t_delta)