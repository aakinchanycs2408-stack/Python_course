i = int(input("enter the measurment in i : "))


def i_to_cm(i):
    return i/2.54

cm = i_to_cm(i)

print(f"{round(cm,2)}")