def selection(salary):
    n = len(salary)
    for i in range(n-1):
        mini = i
        for j in range(i+1,n):
            if salary[j] < salary[mini]:
                mini = j
                salary[mini],salary[i]=salary[i],salary[mini]

            


salary = [24,41,33,42,17]
selection(salary)
print("sorted array is ",salary)

        