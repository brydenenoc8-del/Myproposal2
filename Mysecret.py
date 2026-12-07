
from pathlib import Path
import webbrowser
import os

folder = Path("/storage/emulated/0/Download/BbProposal")
folder.mkdir(parents=True, exist_ok=True)

# PAGE 1: PROPOSAL
proposal = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>For My Bb ❤️</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    background: radial-gradient(circle, #351522, #10070c 75%);
    color: white;
    font-family: Georgia, serif;
    text-align: center;
    overflow: hidden;
}
.card {
    width: 90%;
    max-width: 430px;
    padding: 35px 22px;
    border: 1px solid #b77b86;
    border-radius: 22px;
    background: rgba(35, 12, 23, 0.92);
    box-shadow: 0 0 35px #8b304d55;
    position: relative;
    z-index: 2;
}
.heart { font-size: 55px; animation: beat 1s infinite; }
@keyframes beat {
    50% { transform: scale(1.18); }
}
h1 { color: #f5c5d0; font-size: 29px; }
p { color: #e8cbd3; line-height: 1.7; }
.buttons {
    display: flex;
    justify-content: center;
    gap: 14px;
    margin-top: 28px;
    min-height: 55px;
    position: relative;
}
button {
    border: none;
    border-radius: 30px;
    padding: 14px 24px;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
}
#yes {
    background: linear-gradient(135deg, #f6b6c7, #c65b7b);
    color: #310d1b;
}
#no {
    background: #555;
    color: white;
    position: relative;
}
#message {
    margin-top: 22px;
    color: #ffd6e0;
    font-size: 18px;
    min-height: 48px;
}
.music {
    display: inline-block;
    margin-top: 20px;
    padding: 12px 18px;
    background: transparent;
    color: #f5c5d0;
    border: 1px solid #b77b86;
    border-radius: 25px;
    text-decoration: none;
    font-size: 14px;
}
.floating {
    position: fixed;
    bottom: -30px;
    color: #f49ab4;
    animation: floatUp 7s linear infinite;
    opacity: .6;
    z-index: 1;
}
@keyframes floatUp {
    to { transform: translateY(-110vh) rotate(360deg); opacity: 0; }
}
</style>
</head>
<body>
<div class="card">
    <div class="heart">❤️</div>
    <h1>Can I Be Your Boyfriend, Bb?</h1>
    <p>
        There's something I've been wanting to ask you.
        I've thought about it, and I want to ask you
        something special.
    </p>
    <p>So, Bb... will you let me be your boyfriend? 🥺</p>

    <div class="buttons">
        <button id="yes" onclick="yesClick()">YES ❤️</button>
        <button id="no" onclick="moveNo()">NO 💔</button>
    </div>

    <div id="message"></div>

    <a class="music"
       href="https://www.youtube.com/watch?v=Pzy3wYBxyRc"
       target="_blank">
       🎵 Play our song
    </a>
</div>

<script>
let clicks = 0;

function yesClick() {
    clicks++;

    const message = document.getElementById("message");

    if (clicks === 1) {
        message.innerHTML = "Are you sure? 🥺❤️";
    } else if (clicks === 2) {
        message.innerHTML = "Are you really sure? 🥺💕";
    } else if (clicks === 3) {
        message.innerHTML = "You just made my heart so happy... ❤️";
        setTimeout(() => {
            window.location.href = "yes.html";
        }, 1200);
    }
}

function moveNo() {
    const no = document.getElementById("no");
    const maxX = Math.max(0, window.innerWidth - 110);
    const maxY = Math.max(0, window.innerHeight - 70);

    no.style.position = "fixed";
    no.style.left = Math.random() * maxX + "px";
    no.style.top = Math.random() * maxY + "px";
}

document.getElementById("no").addEventListener("touchstart", function(e) {
    e.preventDefault();
    moveNo();
});

function createHeart() {
    const heart = document.createElement("div");
    heart.className = "floating";
    heart.innerHTML = Math.random() > 0.5 ? "❤" : "♡";
    heart.style.left = Math.random() * 100 + "vw";
    heart.style.fontSize = (15 + Math.random() * 25) + "px";
    heart.style.animationDuration = (5 + Math.random() * 5) + "s";
    document.body.appendChild(heart);
    setTimeout(() => heart.remove(), 10000);
}
setInterval(createHeart, 500);
</script>
</body>
</html>
'''

# PAGE 2: EMOTIONAL YES MESSAGE
yes_page = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>You Said Yes! ❤️</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    min-height: 100vh;
    padding: 35px 15px;
    display: flex;
    justify-content: center;
    align-items: center;
    background: radial-gradient(circle, #42182a, #10070c 75%);
    color: white;
    font-family: Georgia, serif;
}
.card {
    max-width: 550px;
    width: 100%;
    padding: 35px 25px;
    background: rgba(40, 13, 27, .94);
    border: 1px solid #bd8292;
    border-radius: 22px;
    text-align: center;
    box-shadow: 0 0 35px #a13d6255;
    animation: appear 1.2s ease;
}
@keyframes appear {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}
h1 { color: #ffc5d4; font-size: 32px; }
.heart { font-size: 65px; }
.letter {
    color: #f0dce2;
    line-height: 1.9;
    font-size: 16px;
    text-align: left;
    white-space: pre-line;
}
.signature {
    color: #ffc5d4;
    font-size: 21px;
    text-align: right;
    margin-top: 25px;
}
a {
    display: inline-block;
    margin-top: 22px;
    padding: 13px 22px;
    border: 1px solid #d58da2;
    border-radius: 25px;
    color: #ffd4df;
    text-decoration: none;
}
</style>
</head>
<body>
<div class="card">
    <div class="heart">❤️</div>
    <h1>You Said YES!</h1>
    <p style="color:#f5bdcd;">I wish I could see your smile right now. 🥺</p>

    <div class="letter">
My dearest Bb,

I don't even know how to explain how happy I am right now. If you really said yes, I hope you know how much that means to me.

I know that being in a relationship isn't always going to be easy. There will be misunderstandings, difficult days, and moments when we won't understand each other. But I don't want to give up just because things become difficult.

I don't promise that I'll be perfect, because I know I'm not. But I promise to keep learning, to listen to you, to respect you, and to make an effort every day.

I want to be someone you can talk to when you're happy, someone you can lean on when things get hard, and someone who makes you feel appreciated and loved.

I don't want this relationship to be just about sweet words. I want my actions to show you how serious I am about you.

Thank you for giving me this chance. I hope we can create beautiful memories together, grow together, and choose each other even on the days when things aren't easy.

If there's one thing I want you to remember, it's this:

I'm not asking for a perfect love story. I'm asking for a real one, with you.

Thank you for choosing me, Bb. ❤️
    </div>

    <div class="signature">
        With all my love,<br>
        Kei ❤️
    </div>

    <a href="https://www.youtube.com/watch?v=Pzy3wYBxyRc" target="_blank">
        🎵 Play Take All the Love
    </a>
</div>
</body>
</html>
'''

(folder / "index.html").write_text(proposal, encoding="utf-8")
(folder / "yes.html").write_text(yes_page, encoding="utf-8")

print("❤️ Your website has been created!")
print("Location:", folder)
print("Files: index.html and yes.html")

webbrowser.open((folder / "index.html").as_uri())
