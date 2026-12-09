##num = [10,20,30,40,50,60,70]
##target=int(input("enter target value:"))
##l = 0
##r=len(num)-1
##while l<=r:
##  mid=(l + r)//2
##  if num[mid]==target:
##     break
##  if num[mid] < target:
##        l=mid+1
##  else:
##        r=mid-1
##print("found the target index:", mid)

##linear search


##num=[40,10,70,20,60,30,50]
##num.sort()
##print("sorted value",num)
##target = int(input("Enter target:"))
##for i in range(len(num)):
##    if num[i]==target:
##        print("Target found at index:", i)
##        print("Target value:", num[i])
##        break
##else:
##   print("Element not found")

#merge sort

a = [50, 20, 40, 10, 30, 60]
print("original array:", a)
left = a[:3]
right = a[3:]
print("step 1:", left, right)
a1 = left[:1]
a2 = left[1:]
b1 = right[:1]
b2 = right[1:]
print("step 2:",a1,a2,b1,b2)
print("step 3:", a1, a2[:1], a2[1:], b1, b2[:1], b2[1:])
x = a2[:]
y = b2[:]
x2=left[:]
y2=right[:]
x.sort()
y.sort()
x2.sort()
y2.sort()
print("step 4:", a1, x, b1, y)
print("step 5:",x2,y2)
result = sorted(a)
print("final sorted array:", result)   
    
    
