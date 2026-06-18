# Tasbeeh Counter with Loop

zikr = input("Enter a Zikr word: ")
times = int(input("How many times do you want to repeat it? "))

print("\n----- Tasbeeh Counter -----")

for count in range(1, times + 1):
    print(count, "-", zikr)

print("\nYou completed", times, "times of", zikr)
print("May Allah accept your Zikr.")