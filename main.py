''''
student mark analysis
-----------------------
1.Average by subject and student
2.Highest & lowest per subject
3.Overall class topper
4.Pass count per subject
5.Which subject is difficult?
6.Ranking students

'''


import numpy as np

np.random.seed(15)
marks=np.random.randint(10,101,size=(20,5))


average_by_subject=np.mean(marks,axis=0)
average_by_student=np.mean(marks,axis=1)

highest_per_subject=np.max(marks,axis=0)
lowest_per_subject=np.min(marks,axis=0)

total_marks=np.sum(marks,axis=1)
overall_class_topper=np.argmax(total_marks)

count=marks>40
pass_count_per_subject=np.sum(count,axis=0)

difficult_subject=np.argmin(average_by_subject)

order=np.argsort(-total_marks)


print(marks)
print("average_by_subject:",average_by_subject)
print("average_by_student:",average_by_student)
print("highest_per_subject:",highest_per_subject)
print("lowest_per_subject:",lowest_per_subject)
print("overall_class_topper is",overall_class_topper,"marks are",total_marks[overall_class_topper])
print("pass_count_per_subject:",pass_count_per_subject)
print("difficult_subject:",difficult_subject)
print("first_rank:",order[0],"and marks are",total_marks[order][0])
print("first 5 ranks",order[:6],"and marks are",total_marks[order][:6])