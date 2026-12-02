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
