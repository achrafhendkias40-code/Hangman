from toolbox import Hangman, MysteryWord

# make important attributes
hangman = Hangman(6)
magic_word = MysteryWord()

# welcome player
hangman.show_logo()

# randomise a mystery word
guess = ''

# print dashes
dashes = magic_word.dashes()

# tell user to guess
print(f"try to guess mystery word: {dashes}\n")
while not hangman.game_over():
    # guess a letter
    guess = magic_word.guess()

    # check letter
    print(magic_word.check_guess(guess))

    # replace letter in word
    dashes = magic_word.replace(guess, dashes)

    # mark a loss
    magic_word.check_lives(guess, hangman)

    # print code_alpha at gallows
    print(f"mystery word: {dashes}\n")

    # show final result
    if hangman.save(dashes):
        print('you win!')
        break
    if hangman.game_over():
        print('you lost!')