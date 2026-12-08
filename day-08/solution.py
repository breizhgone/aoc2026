from pathlib import Path

data = Path(__file__).with_name("input.txt").read_text().strip()

lines = data.splitlines()

for line in lines:
    if "Seed" in line:
        seed = line.split(": ")[1]
    if "Password start" in line:
        startPwd = line.split(": ")[1]
    if "Password length" in line:
        length = line.split(": ")[1]

length = int(length)
startPwd = int(startPwd) 

# part one  
password = seed
n = 1
while len(password) < startPwd - 1 + length:
    password += password[n - 1:n - 1 + n][::-1]
    n += 1

print("part one password : " + password[startPwd - 1:startPwd - 1 + length])
print("part one password size : " + str(len(password)))


# part two  
password = seed
#  startPwd = startPwd + 100000000000000 not working infinite loop
n = 1
while len(password) < startPwd - 1 + length:
    password += password[n - 1:n - 1 + n][::-1]
    n += 1

print("part two password : " + password[startPwd - 1:startPwd - 1 + length])
print("part one password size : " + str(len(password)))

