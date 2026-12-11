from pathlib import Path

file = Path("input.txt").read_text()
inputs = file.splitlines()

for i in range(len(inputs)):
    inputs[i]= inputs[i].split()[2:]

acc = 2026 ## CHANGE

for input in inputs:
    if "if" in input:
        if eval(''.join(input[4:])):
            acc = eval(''.join(input[0:3]))
    else:
        acc = eval(''.join(input))
        # print(acc)
    # if len(input)==3:
    #     acc = eval(''.join(input))
    #     print(acc)
    #     if input[0]=="acc":
    #         acc += int(input[2])
    #     else:
    #         acc += int(input[0])
    # elif "if" in input:
    #     condition = input[4:]
    #     if condition[1]=='<':
    #         if acc < int(condition[2]):
    #             if input[0]=="acc":
    #                 acc += int(input[2])
    #             else:
    #                 acc += int(input[0])
    #     else:
    #         if acc > int(condition[2]):
    #             if input[0]=="acc":
    #                 acc += int(input[2])
    #             else:
    #                 acc += int(input[0])
    
print(acc)