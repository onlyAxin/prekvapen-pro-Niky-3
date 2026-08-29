import turtle
import threading
from flask import Flask

app = Flask(__name__)

# Zabráníme spuštění více oken současně
spusteno = False
lock = threading.Lock()


def kresleni():
    global spusteno

    try:
        # --------------------------------------------------
        # NASTAVENÍ
        # --------------------------------------------------

        sc = turtle.Screen()
        sc.setup(width=1280, height=800)
        sc.bgcolor("white")
        sc.title("Miluju tě")

        # pomalejší vykreslování
        sc.delay(20)

        heart = turtle.Turtle()
        love = turtle.Turtle()

        heart.speed(2)
        love.speed(2)

        heart.hideturtle()
        love.hideturtle()

        # --------------------------------------------------
        # ČERVENÉ SRDCE
        # --------------------------------------------------

        heart.penup()
        heart.goto(0, -250)
        heart.pendown()

        heart.color("red")
        heart.begin_fill()

        heart.left(45)
        heart.forward(362)
        heart.circle(150, 225)
        heart.left(180)
        heart.circle(150, 225)
        heart.forward(362)

        heart.end_fill()

        # --------------------------------------------------
        # RŮŽOVÉ SRDCE
        # --------------------------------------------------

        heart.penup()
        heart.goto(0, -205)
        heart.setheading(45)
        heart.pendown()

        heart.color("#ff9999")

        heart.begin_fill()

        heart.forward(270)
        heart.circle(110, 225)
        heart.left(180)
        heart.circle(110, 225)
        heart.forward(270)

        heart.end_fill()

        # --------------------------------------------------
        # FUNKCE PRO VYKRESLENÍ TEXTU
        # --------------------------------------------------

        def nakresli_text(t, posun_x, posun_y, barva):

            t.pensize(15)
            t.color(barva)

            t.penup()
            t.goto(-470 + posun_x, -100 + posun_y)
            t.setheading(90)
            t.pendown()

            # M
            t.forward(200)
            t.right(150)
            t.forward(100)
            t.left(120)
            t.forward(100)
            t.right(150)
            t.forward(200)

            # I
            t.penup()
            t.left(90)
            t.forward(30)
            t.pendown()

            t.left(90)
            t.forward(200)

            # L
            t.penup()
            t.right(90)
            t.forward(30)
            t.pendown()

            t.right(90)
            t.forward(200)
            t.left(90)
            t.forward(80)

            # U
            t.penup()
            t.left(90)
            t.forward(200)
            t.right(90)
            t.forward(10)
            t.pendown()

            t.left(270)
            t.forward(160)
            t.circle(40, 180)
            t.forward(160)

            # J
            t.penup()
            t.right(90)
            t.forward(110)
            t.pendown()

            t.right(90)
            t.forward(160)
            t.circle(-40, 180)

            # U
            t.penup()
            t.right(90)
            t.forward(110)
            t.left(90)
            t.forward(160)
            t.pendown()

            t.left(180)
            t.forward(160)
            t.circle(40, 180)
            t.forward(160)

            # MEZERA
            t.penup()
            t.right(90)
            t.forward(150)
            t.pendown()

            # T
            t.forward(80)
            t.left(180)
            t.forward(40)
            t.left(90)
            t.forward(200)

            # Ě
            t.penup()
            t.left(90)
            t.forward(70)
            t.pendown()

            t.left(90)
            t.forward(200)
            t.right(90)
            t.forward(80)

            # spodní část Ě
            t.penup()
            t.right(90)
            t.forward(200)
            t.pendown()

            t.right(90)
            t.forward(80)
            t.right(90)
            t.forward(100)
            t.right(90)
            t.forward(50)

            # háček nad Ě
            t.penup()
            t.left(90)
            t.forward(110)
            t.left(90)
            t.forward(10)
            t.pendown()

            t.right(45)
            t.forward(40)
            t.left(180)
            t.forward(40)
            t.left(90)
            t.forward(40)

            t.hideturtle()

        # --------------------------------------------------
        # ŠEDÝ STÍN
        # --------------------------------------------------

        nakresli_text(love, 8, -8, "#6a6a6a")

        # --------------------------------------------------
        # HLAVNÍ TEXT
        # --------------------------------------------------

        love2 = turtle.Turtle()
        love2.hideturtle()

        nakresli_text(love2, 0, 0, "black")

        # --------------------------------------------------
        # KONEC
        # --------------------------------------------------

        turtle.done()

    except Exception as e:
        print("Chyba při kreslení:", e)

    finally:
        with lock:
            spusteno = False


@app.route("/")
def domov():
    return """
    <h1>Miluju tě ❤️</h1>
    <p>
        <a href="/spustit">
            <button style="font-size:25px; padding:15px;">
                Spustit kreslení
            </button>
        </a>
    </p>
    """


@app.route("/spustit")
def spustit():
    global spusteno

    with lock:
        if spusteno:
            return """
            <h2>Kreslení už běží ❤️</h2>
            <a href="/">Zpět</a>
            """

        spusteno = True

    # Kreslení spustíme mimo Flask request
    vlakno = threading.Thread(target=kresleni, daemon=True)
    vlakno.start()

    return """
    <h2>Kreslení bylo spuštěno ❤️</h2>
    <p>Na počítači by se mělo otevřít okno Turtle.</p>
    <a href="/">Zpět</a>
    """


# --------------------------------------------------
# SPUŠTĚNÍ FLASKU
# --------------------------------------------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )