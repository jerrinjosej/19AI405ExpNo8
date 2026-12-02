# ExpNo 8 : Solve Cryptarithmetic Problem as a Constraint Satisfaction Problem

### Name: Jerrin Jose J

### Register Number: 212225040152

## AIM:

To solve SEND + MORE = MONEY as a constraint satisfaction problem using Python 3.

## Theory

Each distinct letter is a variable with a digit domain from 0 to 9. The all-different constraint requires different letters to use different digits. S and M cannot be zero because they lead multi-digit numbers. The arithmetic equality is the final constraint. Since adding two four-digit numbers produces a five-digit result, M must be 1. The program enumerates distinct assignments to the other seven letters and checks the equation. The completed assignment gives 9567 + 1085 = 10652.

## DESIGN STEPS

### STEP 1:

Fix M = 1 using the carry into the fifth column.

### STEP 2:

Generate distinct digit assignments for S, E, N, D, O, R and Y from the remaining digits.

### STEP 3:

Reject assignments with S = 0.

### STEP 4:

Construct SEND, MORE and MONEY from the assigned place values.

### STEP 5:

Return an assignment satisfying SEND + MORE = MONEY and display the constraints.

## Program:

```python
from itertools import permutations

def solve_cryptarithmetic():
    # M must be 1: adding two four-digit numbers gives five digits.
    M = 1
    digits = [d for d in range(10) if d != M]
    for S, E, N, D, O, R, Y in permutations(digits, 7):
        if S == 0:
            continue
        send = 1000*S + 100*E + 10*N + D
        more = 1000*M + 100*O + 10*R + E
        money = 10000*M + 1000*O + 100*N + 10*E + Y
        if send + more == money:
            mapping = dict(zip('SENDMORY', (S,E,N,D,M,O,R,Y)))
            return send, more, money, mapping
    return None

if __name__ == '__main__':
    solution = solve_cryptarithmetic()
    if solution:
        send, more, money, mapping = solution
        for letter in 'SENDMORY':
            print(f'{letter} = {mapping[letter]}')
        print(f'SEND = {send}')
        print(f'MORE = {more}')
        print(f'MONEY = {money}')
        print(f'Check: {send} + {more} = {money}')
        print('Distinct digits:', len(set(mapping.values())) == 8)
        print('No leading zeros:', mapping['S'] != 0 and mapping['M'] != 0)
    else:
        print('No solution found.')
```

## Output:

### Run 1

```text
$ python cryptarithmetic.py
```

Output:

```text
S = 9
E = 5
N = 6
D = 7
M = 1
O = 0
R = 8
Y = 2
SEND = 9567
MORE = 1085
MONEY = 10652
Check: 9567 + 1085 = 10652
Distinct digits: True
No leading zeros: True
```

## Result:

Thus, the cryptarithmetic problem was solved successfully: SEND = 9567, MORE = 1085 and MONEY = 10652. All eight letters use distinct digits and neither leading digit is zero.

## Reference

Lab template: https://github.com/swedha333/Cryptarithmetic-Problem.git
