import random
import hangman_words
import hangman_arts
lives = 6
chosen_word = random.choice(hangman_words.words)
print(chosen_word)
display=[]
for letter in range(len(chosen_word)):
    display += "_" 
print(display)
game_over = False
while not game_over:
    guess = input("Guess a letter: ").lower()
    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter
    print(display)
    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life. Lives left: {lives}")
        if lives == 0:
            game_over = True
            print("You lose.")
    if "_" not in display:
        game_over = True
        print("You win.")
    print(hangman_arts.arts[lives])


     