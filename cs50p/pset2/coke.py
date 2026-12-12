amountdue = 50

while amountdue > 0:
    print("Amount Due:", amountdue)
    insertcoin = int(input("Insert Coin: "))
    if insertcoin == 25 or insertcoin == 10 or insertcoin == 5:
        amountdue = amountdue - insertcoin

print("Change Owed:", -amountdue)
