with open('input.txt','r') as input_file:
    ex = input_file.readline().split()
    a = int(ex[0])
    b = int(ex[1])

result = a + b

with open('output.txt','w') as output_file:
    output_file.write(str(result))