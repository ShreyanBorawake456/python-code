def bubble(salary):
    n = len(salary)
    for i in range(n):
        swapped = "false"
        for j in range(0,n-i-1):
            if salary[j] > salary[j+1]:
                salary[j],salary[j+1] = salary[j+1],salary[j]
                swapped = "true"
            if not swapped:
                break

salary = [20000,1009990,30887530,434560,5888640]
bubble(salary)
print("sorted...",salary)