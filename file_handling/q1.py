# file = open("learning.txt","r")
# content2 = file.read()
# print(content2)
# file.read()
# file.close()


## wap to read text from learning.txt and find whether it contains the word "sahil"

# file = open("students.txt","r")
# data = file.read()
# name = "sahil"

# if name.lower() in data.lower():
#     print ("yes found it")
# else:
#     print("NOT found it!")

# name = input("name :")
# age = input("age :")
# with open("data.txt","a") as f:
#     data = f.write(name +"\n")
#     data_age = f.write(age +"\n")
#     print("file saved")
#     # print(data, "-" ,data_age)

name = input("name :")
subjects = []
sub = input("subjects :")
subjects.append(sub)
with open("data.txt","a") as f:
    data = f.write(name +"\n")
    sub_data = f.write(sub +"\n")
    print("file saved")
    # print(data, "-" ,data_age)
    total = len(sub)
    print(total)