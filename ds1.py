#student =[1,2,3,4,5]
#total=0;
#print("original answer :",student);
#for i in student:
  #total=total+i;
  #print("cumilative answer:",(total));

data=[10,20,30,40,50]
print("original answer:",data);
for i in range(1, len(data)):
    data[i]+=data[i-1];
print("cumilative anwer:",(data));
data.reverse()
print("reverse answer :",data);
total=0;
for i in range(0,len(data)-1,2):
   total+=data[i]+data[i+1];
   print(data[i]+data[i+1]);
if len(data)%2!=0:
   total+=data[-1];
   print(data[-1]);
print("total cumilative answer:",(total)); 

