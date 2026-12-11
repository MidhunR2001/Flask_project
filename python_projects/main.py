#used flask for web application
from flask import Flask, render_template, request
import random

app = Flask(__name__)

dice_image = [
    "dice-1.svg",
    "dice-2.svg",
    "dice-3.svg",
    "dice-4.svg",
    "dice-5.svg",
    "dice-6.svg"
]

@app.route('/')
def dice_game():
    return render_template('index.html', dice_img = dice_image[0])

@app.route('/roll', methods=['POST'])
def roll():
    #generate a random number between 1 and 6
    random_num = random.randint(0, 5)
    return render_template('index.html', dice_img =dice_image[random_num])

if __name__ == '__main__':
    app.run(debug=True)