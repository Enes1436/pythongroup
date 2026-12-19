import os

# opening and closing files
file = open('example.txt',"r")
file.close()

# using with statement for automatic cloding
with open('example.txt', 'r') as file:
    content = file.reas()


# reading from files
with open('example.txt', 'r') as file:
    content = file.read()
    line = file.readline()

with open('example.txt', 'r') as file:
    file.write('hello, world!')


lines = ['hello, word! \n', 'welcom to python!\n']
with open('example.txt', 'w') as file:
    file.writelines(lines)

with open('example.txt', 'r') as file:
    file.seek(0)
    data = file.read(0)
    print(data)

if os.path.exists('example.txt'):
    print('file exists')

with open('example.txt', 'a') as file:
    file.write('appending new content\n')

data = ' this is some date to write to the filr.\n'
with open('example.binwb') as file:
file.write(data.encode())

with open ('example.bin','rb') as file:
    data = file.read()