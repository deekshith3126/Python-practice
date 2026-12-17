  
d = 0

for i in range(100, 1000):
    inta = i // 100
    intb = (i // 10) % 10
    intc = i % 10

    if inta + intb + intc == 5:
        d = d + 1

print(f"Three digit numbers whose digit sum is equal to 5 are: {d}")
