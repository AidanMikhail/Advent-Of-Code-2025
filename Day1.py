filename = 'Inputs\input-day1'
current = 50
password = 0

pointing = False
with open(filename, 'r') as file:
    for line in file:
        direction = line[:1]
        num = int(line[1:])
        
        for i in range(num):
            current += 1 if direction == 'R' else -1
            if ((current % 100) == 0):
                password += 1
        # current % 100 for password goes here on task 1
    print(password)
