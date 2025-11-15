MOD = 10**9 + 7

n = int(input())
osszeg = n * (n + 1) // 2

if osszeg % 2 != 0:
    print(0)
else:
    cel_osszeg = osszeg // 2
    dp = [0] * (cel_osszeg + 1)
    dp[0] = 1

    for szam in range(1, n + 1):
        for s in range(cel_osszeg, szam - 1, -1):
            dp[s] = (dp[s] + dp[s - szam]) % MOD

    print(dp[cel_osszeg] * pow(2, MOD - 2, MOD) % MOD)
