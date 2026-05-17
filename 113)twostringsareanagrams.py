#two strings are anagrams
s1=input("enter s1")
s2=input("enter s2")
if sorted(s1)==sorted(s2):
    print("sorted s1 and s2 are the anagrams")
else:
    print("sorted s2 and s1 are not anagrams")