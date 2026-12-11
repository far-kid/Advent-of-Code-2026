
from itertools import product

def method1(num): #changed
    return int(str(num).replace("0", "2"))

def method2(num): #same
    return int(oct(num)[2:])

def method3(num): #changed
    return num * 6

def method4(num): #changed
    if num == 0:
        return 9
    return int(str(num) + "9")

def method5(num): #changed
    return int(str(num).replace("1", "9"))

def method6(num): #same
    if num < 10:
        return 0
    return int(str(num)[:-1])

def method7(num): #done
    return num // 3

def method8(num):
    return num * 9 #done

def method9(num): #changed
    if num == 0:
        return 7
    return int(str(num) + "7")


methods = [
    method1, method2, method3,
    method4, method5, method6,
    method7, method8, method9
]

results = set()

# Apply sequences of 1, 2, and 3 methods
for length in range(1, 4):

    # Generate every possible sequence
    for sequence in product(methods, repeat=length):

        num = 0

        # Apply each method one after another
        for method in sequence:
            num = method(num)

        results.add(num)

print(sum(results))


seen  = {0}

while True:
    new = set()
    
    for num in seen:
        for meth in methods:
            result = meth(num)
            
            if result< 10000 and result not in seen:
                new.add(result)
    
    if not new:
        break
    
    seen.update(new)
    
print(sum(seen))