from flask import Flask, render_template, request, redirect 


app = Flask(__name__)

taches =[]

@app.route("/")
def home():
    return render_template("index.html", liste_taches=taches)

@app.route("/ajouter", methods=["POST"])
def ajouter():
    contenu = request.form.get("contenu")
    if contenu:
        taches.append({"texte": contenu, "faite": False})
    return redirect("/")

@app.route("/cocher/<int:index>")
def cocher(index):
    if 0 <= index < len(taches):
        taches[index]["faite"] = not taches[index]["faite"]
    return redirect("/")

@app.route("/supprimer/<int:index>")
def supprimer(index):
    if 0 <= index < len(taches):
        taches.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
    