marks = int(input("Enter your marks: "))
if marks < 0 or marks > 100:
    print("invalid marks")
elif marks >=100:
    print("A grade")
elif marks >=75:
    print("B grade")
elif marks >=60:
    print("C grade")
elif marks >=40:
    print("D grade")
else:
    print("failed")

# Learning Git and GitHub