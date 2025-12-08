
max_range=int(input("Enter the max range: "))
cnt_fizz=0
cnt_buzz=0
cnt_fizz_buzz=0
for i in range(1,max_range):
    if(i%3==0 and i%5==0): # to check if number is divisible by 3 and 5 both
        print("FizzBuzz")
        cnt_fizz_buzz+=1
    elif(i%3==0):
        print("Fizz")
        cnt_fizz+=1
    elif(i%5==0):
        print("Buzz")
        cnt_buzz+=1
    else:
        print(i)

print(f"No of fizzes {cnt_fizz}")
print(f"No of buzzes {cnt_buzz}")
print(f"No of fizzbuzzes {cnt_fizz_buzz}") # to check no of fizz and buzz