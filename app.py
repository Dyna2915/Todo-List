from flask import Flask, render_template, request, redirect 


app = Flask(__name__)

liste_taches =[]

@app.route("/")
def index():
    total= len(liste_taches)
    faites = sum(1 for t in liste_taches if t['faite'])
    a_faire = total - faites
    
    bravo = (total > 0 and faites == total)

    return render_template('index.html',
                           liste_taches=liste_taches,
                           faites=faites,
                           a_faire=a_faire,
                           total=total,
                           bravo=bravo)

@app.route("/ajouter", methods=["POST"])
def ajouter():
    contenu = request.form.get("contenu")
    if contenu:
        liste_taches.append({"texte": contenu, "faite": False})
    return redirect("/")

@app.route("/cocher/<int:index>")
def cocher(index):
    if 0 <= index < len(liste_taches):
        liste_taches[index]["faite"] = not liste_taches[index]["faite"]
    return redirect("/")

@app.route("/supprimer/<int:index>")
def supprimer(index):
    if 0 <= index < len(liste_taches):
        liste_taches.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
    