# toy_game.py
# Jeu autonome — s'exécute localement et écrit une preuve d'exécution
import random
import time
import json
from pathlib import Path

PROOF_FILE = Path("toy_game_run_proof.json")

def play_guess_number():
    print("=== Devine le nombre ===")
    secret = random.randint(1, 100)
    attempts = 0
    start = time.time()
    while True:
        attempts += 1
        try:
            guess = int(input("Entre un nombre entre 1 et 100 (ou 0 pour quitter) : "))
        except ValueError:
            print("Entier attendu.")
            continue
        if guess == 0:
            print("Tu as quitté le jeu.")
            return None
        if guess < secret:
            print("Plus grand.")
        elif guess > secret:
            print("Plus petit.")
        else:
            elapsed = time.time() - start
            print(f"Bravo ! Tu as trouvé en {attempts} essais (temps : {elapsed:.1f}s).")
            proof = {
                "game": "devine_le_nombre",
                "attempts": attempts,
                "time_seconds": round(elapsed, 2),
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }
            try:
                with PROOF_FILE.open("w", encoding="utf-8") as f:
                    json.dump(proof, f, ensure_ascii=False, indent=2)
                print(f"Preuve d'execution sauvegardée dans {PROOF_FILE}")
            except Exception as e:
                print("Impossible d'écrire la preuve :", e)
            return proof

def main():
    print("Bienvenue au petit jeu pédagogique !")
    while True:
        print("\nChoix :")
        print("  1) Jouer à Devine le nombre")
        print("  2) Quitter")
        choice = input(">> ").strip()
        if choice == "1":
            play_guess_number()
        elif choice == "2":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
