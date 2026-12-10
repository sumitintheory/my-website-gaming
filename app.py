from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>My Website | Gaming</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: #080814;
    color: white;
    font-family: Arial, sans-serif;
    text-align: center;
}

header {
    background: #15152b;
    padding: 25px;
    border-bottom: 2px solid #00d9ff;
}

h1 {
    color: #00d9ff;
    text-shadow: 0 0 15px #00d9ff;
}

.owner {
    color: #a78bfa;
    font-size: 14px;
    letter-spacing: 2px;
}

.hero {
    padding: 50px 15px;
}

.hero h2 {
    color: #a78bfa;
    font-size: 35px;
}

.game {
    background: #17172d;
    border: 1px solid #5555aa;
    border-radius: 18px;
    max-width: 420px;
    margin: 20px auto;
    padding: 30px 20px;
}

.score {
    color: #00d9ff;
    font-size: 35px;
    margin: 20px;
}

button {
    padding: 14px 25px;
    margin: 8px;
    border: none;
    border-radius: 10px;
    background: #00d9ff;
    font-weight: bold;
    cursor: pointer;
}

button:disabled {
    opacity: 0.4;
}

footer {
    margin-top: 50px;
    padding: 25px;
    background: #15152b;
    color: #aaa;
}

@media(max-width: 500px) {
    .hero h2 { font-size: 27px; }
    .game { margin: 15px; }
}
</style>
</head>

<body>

<header>
    <h1>MY WEBSITE 🎮</h1>
    <p>YOUR GAMING WORLD</p>
    <p class="owner">CREATED BY SUMIT SHARMA</p>
    <p class="owner">OWNER & CREATOR</p>
</header>

<section class="hero">
    <h2>WELCOME GAMER!</h2>
    <p>Enter the gaming world.</p>
    <p>Play. Compete. Beat your score.</p>
</section>

<section class="game">
    <h2>CLICK RUSH</h2>
    <p>Click as many times as possible in 10 seconds!</p>

    <div class="score">
        Score: <span id="score">0</span>
    </div>

    <h3 id="timer">Time: 10</h3>

    <button id="start" onclick="startGame()">
        START GAME
    </button>

    <button id="clicker" onclick="addScore()" disabled>
        CLICK ME!
    </button>

    <p id="result">Ready to play?</p>
</section>

<footer>
    <p>MY WEBSITE © 2026</p>
    <p>Designed by SUMIT SHARMA</p>
</footer>

<script>
let score = 0;
let time = 10;
let playing = false;
let interval;

function startGame() {
    if (playing) return;

    score = 0;
    time = 10;
    playing = true;

    document.getElementById("score").innerText = score;
    document.getElementById("timer").innerText = "Time: 10";
    document.getElementById("result").innerText = "Game Started!";

    document.getElementById("start").disabled = true;
    document.getElementById("clicker").disabled = false;

    interval = setInterval(function() {
        time--;

        document.getElementById("timer").innerText =
            "Time: " + time;

        if (time <= 0) {
            clearInterval(interval);
            playing = false;

            document.getElementById("clicker").disabled = true;
            document.getElementById("start").disabled = false;

            document.getElementById("result").innerText =
                "Game Over! Your score: " + score;
        }
    }, 1000);
}

function addScore() {
    if (!playing) return;

    score++;
    document.getElementById("score").innerText = score;
}
</script>

</body>
</html>
"""

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
