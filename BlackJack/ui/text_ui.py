from game.blackjack import Round
from game.player import Player, Dealer
from game.deck import Deck

def run_text_ui():
    """Run the text-based blackjack game."""
    print("=" * 50)
    print("Welcome to Blackjack!")
    print("=" * 50)
    
    while True:
        deck = Deck()
        if hasattr(deck, "shuffle"):
            deck.shuffle()

        player = Player("Player")
        rnd = Round(deck, player, Dealer())

        result = rnd.play()
        
        print("\n" + "=" * 50)
        if result == "Player":
            print("🎉 Player wins!")
        elif result == "Dealer":
            print("😞 Dealer wins!")
        else:
            print("🤝 Push (tie).")
        print("=" * 50)
        
        play_again = input("\nPlay another round? (y/n): ").strip().lower()
        if not play_again.startswith('y'):
            print("\nThanks for playing!")
            break
        print("\n")
