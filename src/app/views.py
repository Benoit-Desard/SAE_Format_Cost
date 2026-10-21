from .app import app
from flask import render_template

from . import models

@app.route('/')
def home():
    return render_template("base.html", title = "Form@Cost'O")

#? exemple
lst_dep = [models.Departement(-1, "")]
for x in range(20):
    lst_dep.append(
        models.Departement(x, "Departement " + str(x))
    )

lst_niveaux = [models.Niveau(-1, "", -1, -1, -1, -1)]
for x in range(20):
    lst_niveaux.append(
        models.Niveau(x, "Niveau " + str(x), 100, 100, 100, x)
    )

lst_parcours = [models.Parcours(-1, "")]
for x in range(20):
    lst_parcours.append(
        models.Parcours(x, "Parcours " + str(x))
    )
#?

@app.route('/consultation/')
def consultation():
    # exemple
    return render_template("consultation.html", departements = lst_dep, niveaux = lst_niveaux, parcours = lst_parcours)
    # fin exemple

@app.route('/consultation/search/')
def consultation_search():
    return

# @app.route('/M3C/create/')
# def render_create_m3c():
#     return render_template("m3c.create.html")

if __name__ == "__main__":
    app.run()