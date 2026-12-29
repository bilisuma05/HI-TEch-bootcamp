import random
test_seed= int(input("create a seed number: "))
random.seed(test_seed)

nameask=input("give me everybody's names separate with comma ")
names=nameask.split(",")
random_name=random.choice(names)
print(random_name) 

exercise 3
row1=[" "," "," "]
row2=[" "," "," "]
row3=[" "," "," "]
map=[row1,row2,row3]
print(f"{row1}\n{row2}\n{row3}\n")
position=input("where do u wanna put the treasure? ")

horizontal=int(position[0])
vertical=int(position[1])

selected_row= map[vertical-1]
selected_row[horizontal-1]="x"

print(f"{row1}\n{row2}\n{row3}\n")