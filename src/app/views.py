from .app import app
from pathlib import Path

from flask import render_template, send_file

from sql import tables_ORM
from sql import interactBD as i

@app.route('/')
def home():
    return render_template("base.html", title = "Form@Cost'O")

@app.route('/insertion/')
def insertion():
    return render_template("insertion.html")

@app.route('/insertion/template/')
def download_template():
    template_path = Path(__file__).resolve().parents[2] / "Datas" / "fichier_template.xlsx"
    return send_file(
        template_path,
        as_attachment=True,
        download_name="fichier_template.xlsx",
    )

# #? exemple
# lst_dep = [models.Departement(-1, "")]
# for x in range(20):
#     lst_dep.append(
#         models.Departement(x, "Departement " + str(x))
#     )

# lst_niveaux = [models.Niveau(-1, "", -1, -1, -1, -1)]
# for x in range(20):
#     lst_niveaux.append(
#         models.Niveau(x, "Niveau " + str(x), 100, 100, 100, x)
#     )

# lst_parcours = [models.Parcours(-1, "")]
# for x in range(20):
#     lst_parcours.append(
#         models.Parcours(x, "Parcours " + str(x))
#     )
# #?

@app.route('/consultation/')
def consultation():
    ibd = i.InteractBD("o22504126", "o22504126", "DBo22504126") #TODO: change for the connexion
    return render_template(
        "consultation.html",
        departements = idb.get_departements(),
        niveaux = idb.get_niveaux(),
        parcours = idb.get_parcours()
    )

@app.route('/consultation/search/')
def consultation_search():
    ibd = i.InteractBD("o22504126", "o22504126", "DBo22504126") #TODO: change for the connexion
    return render_template(
        "consultation.search.html",
        #TODO: mettres infos
    )

# @app.route('/M3C/create/')
# def render_create_m3c():
#     return render_template("m3c.create.html")

if __name__ == "__main__":
    app.run()