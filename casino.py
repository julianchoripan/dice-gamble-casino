import random

def main():
    coins = 100
    print("Bienvenido al Casino de la Fortuna\n")
    print("Intenta adivinar el tiro de la computadora para ganar el valor duplicado de tu apuesta\n")
    
    while coins > 0:
        gamble = input_validator(coins)
        computer_roll = random.randint(1, 6)
        print(f"Tiro de la computadora: {computer_roll}")

        if gamble != computer_roll:
            print("No acertaste el número")
            coins -= gamble
            print(f"Monedas restantes: {coins}")
        else: 
            coins += gamble * 2
            print("Acertaste, tu apuesta se triplica")
            print(f"Ganancia: {gamble * 2}")
            print(f"Monedas restantes: {coins}")

    print("Quedaste en bancarrota!")

def input_validator(coins):
    error_message = "Debes apostar entre 1 y"
    while True:
        try:
            coin_amount = int(input("Cuántas monedas quieres apostar? "))
            if coin_amount > 0 and coin_amount <= coins:
                return coin_amount
            else: 
                print(f"{error_message} {coins} monedas")
        except:
            print(f"{error_message} {coins} monedas")

if __name__ == "__main__":
    main()
