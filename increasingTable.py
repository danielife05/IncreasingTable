MOD = 998244353

def increasing_table(n, A, B):
    # BANDERAS
    in_a = [False] * (2 * n + 2)
    in_b = [False] * (2 * n + 2)
    # INDEXACION
    for num in A:
        in_a[num] = True
    for num in B:
        in_b[num] = True
    # 0 -> false, 1 -> false, 2 -> true ...

    dp = [0] * (n + 1) 
    # celdas llenas en f1 - celdas llenas en f2 = k
    # dp[k] = combinaciones posibles
    # Ejemplo: f1=3, f2=1 -> k=2
    # Ejemplo dp[2] = 5 (combinaciones posibles)

    dp[0] = 1
    # PROBLEMA
    # f1=4, f2=2 -> k=2 
    # f1=5, f2=3 -> k=2
    # f1=6, f2=4 -> k=2

    # Asegurar orden ascendente
    for pos in range(1, 2 * n + 1):
        num = pos
        new_dp = [0] * (n + 1) # en "memoria"
        # para cada balance posible..
        for balance in range(n + 1):
            if dp[balance] ==0:
                continue
            # numeros ya asignados
            total_assigned = pos - 1
            # celdas llenas en f1 y f2
            # c1 - c2 = balance
            # c1 + c2 = total_assigned

            c1 = (total_assigned + balance) // 2 # [2c1] / 2 = c1
            c2 = (total_assigned - balance) // 2 # [2c2] / 2 = c2

            # c1 = A
            # c2 = B
            if in_a[num] or (not in_b[num]):
                new_balance = balance + 1
                if new_balance <= n:
                    new_c1 = c1 + 1
                    if new_c1 <= n:
                        new_dp[new_balance] = (new_dp[new_balance] + dp[balance]) % MOD

            if in_b[num] or (not in_a[num]):
                new_balance = balance - 1
                if new_balance >= 0:
                    new_c2 = c2 + 1
                    if new_c2 <= n:
                        new_dp[new_balance] = (new_dp[new_balance] + dp[balance]) % MOD
        dp=new_dp

    return dp[0]

n = int(input())

a_input = list(map(int, input().split()))
x, a = a_input[0], a_input[1:]

b_input = list(map(int, input().split()))
y, b = b_input[0], b_input[1:]

result = increasing_table(n, a, b)
print(result)