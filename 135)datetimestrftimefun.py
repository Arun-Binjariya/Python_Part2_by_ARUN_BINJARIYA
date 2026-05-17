"""
%A day tuesday
%a short day tue
%B Month december
%b short month dec
%m number month 12
%Y year 2025
%y short year 25
%H hour (24) 18
%I hour (12) 6
%p am/pm
%M minute
%S second
%f microsecond
%d date short 17
%D date 17/10/24
"""
import datetime
x=datetime.datetime.now()
print(x)
print(x.strftime("%A"))
print(x.strftime("%a"))
print(x.strftime("%B"))
print(x.strftime("%b"))
print(x.strftime("%p"))
print(x.strftime("%m"))
print(x.strftime("%Y"))
print(x.strftime("%y"))
print(x.strftime("%H"))
print(x.strftime("%I"))
print(x.strftime("%M"))
print(x.strftime("%S"))
print(x.strftime("%f"))
print(x.strftime("%d"))
print(x.strftime("%D"))



