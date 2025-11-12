print("Enter marks obtained in 4 subjects out of 100")
maths = int(input("math: "))
hindi = int(input("hindi: "))
english = int(input("english: "))
science = int(input("science: "))

sum = maths+hindi+english+science

percentage = (sum/400)*100
print("Percentage is:", percentage)

