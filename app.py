import base64
import io
import os
import socket

from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

PISAVA = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def narisi_tekst(draw, tekst, slika, zgoraj):
    tekst = tekst.upper()
    velikost = slika.width // 10

    while True:
        pisava = ImageFont.truetype(PISAVA, velikost)
        obroba = max(2, velikost // 15)
        levo, vrh, desno, dno = draw.textbbox((0, 0), tekst, font=pisava, stroke_width=obroba)
        sirina = desno - levo
        visina = dno - vrh
        if sirina <= slika.width * 0.95 or velikost <= 10:
            break
        velikost -= 2

    x = (slika.width - sirina) / 2
    if zgoraj:
        y = slika.height * 0.03
    else:
        y = slika.height - visina - slika.height * 0.05

    draw.text((x, y), tekst, font=pisava, fill="white",
              stroke_width=obroba, stroke_fill="black")


@app.route("/", methods=["GET", "POST"])
def index():
    kontejner = socket.gethostname()

    if request.method == "GET":
        return render_template("index.html", kontejner=kontejner)

    slika = Image.open(request.files["slika"].stream).convert("RGB")

    draw = ImageDraw.Draw(slika)
    narisi_tekst(draw, request.form["zgoraj"], slika, zgoraj=True)
    narisi_tekst(draw, request.form["spodaj"], slika, zgoraj=False)

    medpomnilnik = io.BytesIO()
    slika.save(medpomnilnik, format="PNG")
    meme = base64.b64encode(medpomnilnik.getvalue()).decode("ascii")

    return render_template("result.html", meme=meme, kontejner=kontejner)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
