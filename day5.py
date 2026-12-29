student_heights = (input("input a list of student heights ").split())
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])
print(student_heights)

total_sum=0
total_student=0
for height in student_heights:
    total_sum+=height

for student in student_heights:
    total_student+=1  

average=total_sum/total_student   

print(average)