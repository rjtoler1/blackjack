#random variable

 

import random

 

#Card Setup

 

suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']

ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

 

 

#Make sure there are values to each of the strings

 

values = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,

          '10': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}

 

 

def deal_card(deck):

    return deck.pop()

 

def calculate_value(hand):

    value = sum(values[card[0]] for card in hand)

    aces = sum(1 for card in hand if card[0] == 'Ace')

    while value > 21 and aces:

        value -= 10

        aces -= 1

    return value

 

def show_hand(player, hand, hide_first=False):

    if hide_first:

        print(f"{player}'s Hand: (Hidden), {hand[1][0]} of {hand[1][1]}")

    else:

        cards = ', '.join(f"{r} of {s}" for r, s in hand)

        print(f"{player}'s Hand: {cards} (Value: {calculate_value(hand)})")

 

def is_blackjack(hand):

    return calculate_value(hand) == 21 and len(hand) == 2

 

 

# blackjack main game logic

 

def play_blackjack():

    print("Welcome to Blackjack!")

#Starting Moola

    pot = 1000

    min_bet = 10

 

    while pot >= min_bet:

        print(f"\nYour pot: ${pot}")

        while True:

            try:

                bet = int(input(f"Place your bet (minimum ${min_bet}): "))

                if bet < min_bet:

                    print("Minimum bet not met.")

                elif bet > pot:

                    print("You don’t have enough moola.")

                else:

                    break

            except ValueError:

                print("Enter a valid number.")

 

# build and shuffle deck

        deck = [(r, s) for r in ranks for s in suits]

        random.shuffle(deck)

 

# The intitial deal set up

        player_hand = [deal_card(deck), deal_card(deck)]

        dealer_hand = [deal_card(deck), deal_card(deck)]

 

        print()

        show_hand("Dealer", dealer_hand, hide_first=True)

        show_hand("Player", player_hand)

 

# Check for Blackjack

        player_blackjack = is_blackjack(player_hand)

        dealer_blackjack = is_blackjack(dealer_hand)

 

        if player_blackjack or dealer_blackjack:

            show_hand("Dealer", dealer_hand)

            if player_blackjack and dealer_blackjack:

                print("Both have Blackjack! It's a push.")

            elif player_blackjack:

                winnings = int(bet * 1.5)

                print(f"Blackjack!!! You win ${winnings}.")

                pot += winnings

            else:

                print("Dealer has Blackjack:/ You lose.")

                pot -= bet

            continue

 

# possible insurance option as an extra

        if dealer_hand[0][0] == 'Ace':

            choice = input("Dealer shows Ace.Do you want to buy insurance for half your bet? (y/n): ").lower()

            if choice == 'y':

                insurance_bet = bet / 2

                if is_blackjack(dealer_hand):

                    print("Dealer has Blackjack! Insurance pays 2:1.")

                    pot += insurance_bet

                else:

                    print("Dealer does not have Blackjack. Insurance lost.")

                    pot -= insurance_bet

 

# When player goes

        while True:

            value = calculate_value(player_hand)

            if value > 21:

                print("You bust! Dealer wins.")

                pot -= bet

                break

 

            print("\nOptions: (H)it, (S)tand, (D)ouble down, (U)Surrender")

            choice = input("Choose: ").lower()

 

            if choice == 'h':

                player_hand.append(deal_card(deck))

                show_hand("Player", player_hand)

            elif choice == 's':

                break

            elif choice == 'd':

                if pot >= bet * 2:

                    pot -= bet

                    bet *= 2

                    player_hand.append(deal_card(deck))

                    show_hand("Player", player_hand)

                    break

                else:

                    print("Not enough funds to double down.")

            elif choice == 'u':

                print("You surrendered. You lose half your bet.")

                pot -= bet / 2

                break

            else:

                print("Wrong choice.")

 

# player already bust

        if calculate_value(player_hand) > 21:

            continue 

 

# Dealer's turn

        print("\nDealer's turn:")

        show_hand("Dealer", dealer_hand)

        while calculate_value(dealer_hand) < 17:

            dealer_hand.append(deal_card(deck))

            show_hand("Dealer", dealer_hand)

 

        dealer_value = calculate_value(dealer_hand)

        player_value = calculate_value(player_hand)

        print(f"\nYour total: {player_value} | Dealer total: {dealer_value}")

 

# determine the outcome for player input

        if dealer_value > 21:

            print("Dealer busts! You win!")

            pot += bet

        elif player_value > dealer_value:

            print("You win!")

            pot += bet

        elif player_value < dealer_value:

            print("Dealer wins!")

            pot -= bet

        else:

            print("Push! Bet returned.")

 

# if the player wants to continue

        again = input("\nDo you wanna play another round? (y/n): ").lower()

        if again != 'y':

            break

 

    print(f"\nGame over! Final pot : ${pot}")

 

# Runs the game complete all to main function from return values

 

if __name__ == "__main__":

    play_blackjack()

 
