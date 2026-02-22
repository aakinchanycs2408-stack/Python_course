p1 = ("Make a lot of money")
p2 = ("buy now")
p3 = ("subscribe this")
p4 = ("click this")

message = input("enter your comment : ")

if(p1 in message and p2 in message and p3 in message and p4 in message):
    print("spam message warning!")

else:
    print("your message is safe")  