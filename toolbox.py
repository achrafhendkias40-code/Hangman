from hangman.database import WORDS
from random import choice
from hangman.art import logo

class Hangman:
    def __init__(self, lives):
        self.lives = lives
        self.logo = logo

    def show_logo(self):
        print('-----Welcome to Hangman!-----\n')
        print(self.logo)

    def save(self, dashes):
        return not '_' in dashes

    def live_off(self):
        self.lives -= 1

    def game_over(self):
        return self.lives == 0

class MysteryWord:
    def __init__(self):
        self.word = choice(WORDS)

    def guess(self):
        letter = input('Guess a letter: ')
        return letter

    def check_guess(self, letter):
        return letter in self.word

    def dashes(self):
        dashes = ''
        for letter in self.word:
            dashes += '_'
        return dashes

    def replace(self, letter, dashes):
        dashes_list = list(dashes)
        for index in range(len(dashes_list)):
            if letter == self.word[index]:
                dashes_list[index] = letter
        dashes = ''.join(dashes_list)
        return dashes

    def check_lives(self, letter, person):
        if not self.check_guess(letter):
            person.live_off()