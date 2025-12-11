#dinamikus programozás
MOD = 10**9 + 7 #modularis aritemtika

n = int(input())
osszeg = n * (n + 1) // 2 #számok összege

if osszeg % 2 != 0: #páratlan eset
    print(0)
else:
    cel_osszeg = osszeg // 2
    dp = [0] * (cel_osszeg + 1) #hány módon választható ki a számokból részhalmaz
    dp[0] = 1

    for szam in range(1, n + 1):
        for s in range(cel_osszeg, szam - 1, -1): #visszafelé iterálunk, hogy minden szám csak egyszer használódjon
            dp[s] = (dp[s] + dp[s - szam]) % MOD #hány módon érjük el az összeget

    print(dp[cel_osszeg] * pow(2, MOD - 2, MOD) % MOD) #oszani kell 2-vel a felbontást
