from flask import Flask, session, redirect, request, render_template, url_for

app = Flask(__name__)
app.secret_key = "iroeUp"

def tabuleiro_inicial():
    return ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

def verificar_vencedor(tab, simbolo):
    combinacoes = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in combinacoes:
        if tab[a] == tab[b] == tab[c] == simbolo:
            return True
    return False

def verificar_empate(tab):
    for posicao in tab:
        if posicao not in ['X', 'O']:
            return False
    return True

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/iniciar", methods=["POST"])
def iniciar():
    jogador_x = request.form.get("jogador_x", "Jogador X").strip()
    jogador_o = request.form.get("jogador_o", "Jogador O").strip()
    if not jogador_x: jogador_x = "Jogador X"
    if not jogador_o: jogador_o = "Jogador O"
    session["jogador_x"] = jogador_x
    session["jogador_o"] = jogador_o
    return redirect(url_for("jogo"))

@app.route("/jogo")
def jogo():
    if "tabuleiro" not in session:
        session["tabuleiro"] = tabuleiro_inicial()
        session["turno"] = "X"
        session["vencedor"] = None
        session["empate"] = False
        session["placar_x"] = 0
        session["placar_o"] = 0
    return render_template("jogo.html",
        tabuleiro=session["tabuleiro"],
        turno=session["turno"],
        jogador_x=session["jogador_x"],
        jogador_o=session["jogador_o"],
        vencedor=session["vencedor"],
        empate=session["empate"],
        placar_x=session["placar_x"],
        placar_o=session["placar_o"],
    )

@app.route("/jogar/<int:posicao>")
def jogar(posicao):
    if session.get("vencedor") or session.get("empate"):
        return redirect(url_for("jogo"))

    tab = session["tabuleiro"]
    turno = session["turno"]

    if 0 <= posicao <= 8 and tab[posicao] not in ["X", "O"]:
        tab[posicao] = turno
        session["tabuleiro"] = tab
        session.modified = True

        if verificar_vencedor(tab, turno):
            session["vencedor"] = turno
            if turno == "X":
                session["placar_x"] = session["placar_x"] + 1
            else:
                session["placar_o"] = session["placar_o"] + 1

        elif verificar_empate(tab):
            session["empate"] = True

        else:
            session["turno"] = "O" if turno == "X" else "X"

    return redirect(url_for("jogo"))

@app.route("/reiniciar")
def reiniciar():
    session["tabuleiro"] = tabuleiro_inicial()
    session["turno"] = "X"
    session["vencedor"] = None
    session["empate"] = False
    return redirect(url_for("jogo"))

@app.route("/novo_jogo")
def novo_jogo():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)