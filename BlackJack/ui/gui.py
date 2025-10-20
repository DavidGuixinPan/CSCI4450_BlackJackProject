import tkinter as tk
from tkinter import messagebox
from game.blackjack import Round
from game.player import Player, Dealer
from game.deck import Deck

class BlackjackGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blackjack Game")
        self.root.geometry("800x600")
        self.root.configure(bg="#1a5f1a")
        
        # Game components
        self.deck = None
        self.player = None
        self.round = None
        
        # GUI components
        self.create_widgets()
        self.new_game()
    
    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="♠️ BLACKJACK ♥️", 
                        font=("Arial", 24, "bold"), bg="#1a5f1a", fg="gold")
        title.pack(pady=10)
        
        # Dealer area
        self.dealer_frame = tk.Frame(self.root, bg="#0d4d0d", 
                                     relief=tk.RIDGE, borderwidth=3)
        self.dealer_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.dealer_label = tk.Label(self.dealer_frame, text="DEALER", 
                                      font=("Arial", 16, "bold"), bg="#0d4d0d", fg="white")
        self.dealer_label.pack(pady=5)
        
        self.dealer_cards = tk.Label(self.dealer_frame, text="", 
                                      font=("Arial", 14), bg="#0d4d0d", fg="white",
                                      wraplength=700, justify=tk.CENTER)
        self.dealer_cards.pack(pady=20)
        
        # Player area
        self.player_frame = tk.Frame(self.root, bg="#0a3d0a", 
                                     relief=tk.RIDGE, borderwidth=3)
        self.player_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.player_label = tk.Label(self.player_frame, text="PLAYER", 
                                      font=("Arial", 16, "bold"), bg="#0a3d0a", fg="white")
        self.player_label.pack(pady=5)
        
        self.player_cards = tk.Label(self.player_frame, text="", 
                                      font=("Arial", 14), bg="#0a3d0a", fg="white",
                                      wraplength=700, justify=tk.CENTER)
        self.player_cards.pack(pady=20)
        
        # Buttons
        self.button_frame = tk.Frame(self.root, bg="#1a5f1a")
        self.button_frame.pack(pady=20)
        
        self.hit_button = tk.Button(self.button_frame, text="HIT", 
                                     command=self.hit, font=("Arial", 14, "bold"),
                                     width=12, height=2, bg="#4CAF50", fg="white",
                                     activebackground="#45a049", state=tk.NORMAL)
        self.hit_button.pack(side=tk.LEFT, padx=10)
        
        self.stand_button = tk.Button(self.button_frame, text="STAND", 
                                       command=self.stand, font=("Arial", 14, "bold"),
                                       width=12, height=2, bg="#f44336", fg="white",
                                       activebackground="#da190b", state=tk.NORMAL)
        self.stand_button.pack(side=tk.LEFT, padx=10)
        
        self.new_game_button = tk.Button(self.button_frame, text="NEW GAME", 
                                          command=self.new_game, font=("Arial", 14, "bold"),
                                          width=12, height=2, bg="#2196F3", fg="white",
                                          activebackground="#0b7dda")
        self.new_game_button.pack(side=tk.LEFT, padx=10)
    
    def new_game(self):
        self.deck = Deck()
        if hasattr(self.deck, "shuffle"):
            self.deck.shuffle()
        
        self.player = Player("Player")
        self.round = Round(self.deck, self.player, Dealer())
        self.round.deal_initial()
        
        self.hit_button.config(state=tk.NORMAL)
        self.stand_button.config(state=tk.NORMAL)
        
        self.update_display(hide_dealer=True)
        
        # Check for immediate blackjack
        if self.player.hand_value() == 21 or self.round.dealer.hand_value() == 21:
            self.end_round()
    
    def update_display(self, hide_dealer=False):
        # Update player display
        player_hand_str = ", ".join(str(card) for card in self.player.hand)
        player_value = self.player.hand_value()
        player_status = ""
        
        if self.player.is_busted():
            player_status = " - BUST!"
        elif player_value == 21:
            player_status = " - BLACKJACK!" if len(self.player.hand) == 2 else " - 21!"
        
        self.player_cards.config(text=f"{player_hand_str}\n\nValue: {player_value}{player_status}")
        
        # Update dealer display
        if hide_dealer and len(self.round.dealer.hand) > 0:
            dealer_display = f"{self.round.dealer.hand[0]}, 🂠 (Hidden)"
        else:
            dealer_hand_str = ", ".join(str(card) for card in self.round.dealer.hand)
            dealer_value = self.round.dealer.hand_value()
            dealer_status = ""
            
            if self.round.dealer.is_busted():
                dealer_status = " - BUST!"
            elif dealer_value == 21:
                dealer_status = " - BLACKJACK!" if len(self.round.dealer.hand) == 2 else " - 21!"
            
            dealer_display = f"{dealer_hand_str}\n\nValue: {dealer_value}{dealer_status}"
        
        self.dealer_cards.config(text=dealer_display)
    
    def hit(self):
        self.player.add_card(self.deck.deal())
        self.update_display(hide_dealer=True)
        
        if self.player.is_busted() or self.player.hand_value() == 21:
            self.end_round()
    
    def stand(self):
        self.end_round()
    
    def end_round(self):
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)
        
        # Dealer plays
        if not self.player.is_busted():
            self.round.dealer.play_out(self.deck)
        
        # Show all cards
        self.update_display(hide_dealer=False)
        
        # Determine winner
        result = self.round.determine_winner()
        
        if result == "Player":
            messagebox.showinfo("Game Result", "🎉 You Win! 🎉")
        elif result == "Dealer":
            messagebox.showinfo("Game Result", "😞 Dealer Wins!")
        else:
            messagebox.showinfo("Game Result", "🤝 Push (Tie)!")

def run_gui():
    root = tk.Tk()
    app = BlackjackGUI(root)
    root.mainloop()