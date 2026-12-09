num = int(input("enter the number:"))
count = 0
while num > 0:
    num = num // 10
    count += 1
print("The number of digits in the number is:", count)



total = 0
for i in range(1, 111111):
    total += i
print("The sum of the first 10 natural numbers is:", total)

for i in range(1,26):
    if i%2!=0:
        print(i)



i = 1
count = 0
while i <= 50:
    count = count + i
    i = i+1
print(count)