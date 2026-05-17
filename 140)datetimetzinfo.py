import datetime
import pytz
dt = datetime.datetime.today()
dn=datetime.datetime.now()
dc=datetime.datetime.now(datetime.UTC)
print(dt)
print(dn)
print(dc)
a=datetime.datetime(2026,9,7,2,4,tzinfo=pytz.UTC)
print(a)