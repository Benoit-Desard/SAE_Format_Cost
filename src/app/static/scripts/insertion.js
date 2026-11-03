const fichier = document.getElementById("fichier");
const zoneDepot = document.querySelector(".zone-depot");
const fichiersSelectionnes = document.getElementById("fichiersSelectionnes");
const formulaireImport = document.getElementById("formulaireImport");
const progressionImport = document.getElementById("progressionImport");
const barreProgression = document.getElementById("barreProgression");
const pourcentageImport = document.getElementById("pourcentageImport");
const etapeImport = document.getElementById("etapeImport");
const boutonValidation = document.getElementById("validerBtn");
const resultatsImport = document.getElementById("resultatsImport");
let fichiers = [];
const extensionsExcel = [".xls", ".xlsx", ".xlsm"];

function estFichierExcel(file) {
    const nom = file.name.toLowerCase();
    return extensionsExcel.some((extension) => nom.endsWith(extension));
}

function mettreAJourFichiers(files) {
    const nouveauxFichiers = Array.from(files);
    const nomsExistants = new Set(fichiers.map((file) => file.name));
    fichiers = fichiers.concat(
        nouveauxFichiers.filter(
            (file) => estFichierExcel(file) && !nomsExistants.has(file.name),
        ),
    );
    synchroniserInput();
    afficherFichiers();
}

function afficherFichiers() {
    fichiersSelectionnes.replaceChildren();
    fichiersSelectionnes.hidden = fichiers.length === 0;

    fichiers.forEach((file, index) => {
        const ligne = document.createElement("div");
        ligne.className = "fichier-selectionne";

        const nom = document.createElement("span");
        nom.className = "nom-fichier";
        nom.textContent = file.name;

        const supprimer = document.createElement("button");
        supprimer.className = "supprimer-fichier";
        supprimer.type = "button";
        supprimer.setAttribute("aria-label", `Supprimer ${file.name}`);
        supprimer.textContent = "×";
        supprimer.addEventListener("click", () => {
            fichiers.splice(index, 1);
            synchroniserInput();
            afficherFichiers();
        });

        ligne.append(nom, supprimer);
        fichiersSelectionnes.append(ligne);
    });
}

fichier.addEventListener("change", () => {
    mettreAJourFichiers(fichier.files);
});

zoneDepot.addEventListener("dragover", (event) => {
    event.preventDefault();
});

zoneDepot.addEventListener("drop", (event) => {
    event.preventDefault();
    mettreAJourFichiers(event.dataTransfer.files);
});

function synchroniserInput() {
    const dataTransfer = new DataTransfer();
    fichiers.forEach((file) => dataTransfer.items.add(file));
    fichier.files = dataTransfer.files;
}

function viderFileImport() {
    fichiers = [];
    synchroniserInput();
    afficherFichiers();
}

async function suivreImportation(identifiant) {
    const reponse = await fetch(`/insertion/progression/${identifiant}`);
    if (!reponse.ok) {
        throw new Error("Impossible de récupérer la progression.");
    }

    const importation = await reponse.json();
    barreProgression.value = importation.pourcentage;
    pourcentageImport.textContent = `${importation.pourcentage} %`;
    etapeImport.textContent = importation.etape;

    if (importation.statut === "termine" || importation.statut === "erreur") {
        afficherResultats(importation);
        boutonValidation.disabled = false;
        if (importation.statut === "erreur") {
            etapeImport.textContent = `Erreur : ${importation.etape}`;
        }
        return importation;
    }

    return new Promise((resolve) => {
        window.setTimeout(
            () => suivreImportation(identifiant).then(resolve),
            500,
        );
    });
}

function afficherResultats(importation) {
    resultatsImport.replaceChildren();
    importation.resultats.forEach((resultat) => {
        const ligne = document.createElement("p");
        ligne.className = resultat.valide
            ? "resultat-valide"
            : "resultat-invalide";
        ligne.textContent = `${resultat.valide ? "✅" : "❌"} ${
            resultat.fichier
        }${resultat.feuille ? ` — ${resultat.feuille}` : ""} : ${
            resultat.message
        }`;
        resultatsImport.append(ligne);
    });
    resultatsImport.hidden = importation.resultats.length === 0;
}

formulaireImport.addEventListener("submit", async (event) => {
    event.preventDefault();
    boutonValidation.disabled = true;
    progressionImport.hidden = false;
    resultatsImport.replaceChildren();
    resultatsImport.hidden = true;
    etapeImport.textContent = "Envoi des fichiers...";
    barreProgression.value = 0;
    pourcentageImport.textContent = "0 %";

    try {
        const reponse = await fetch(formulaireImport.action, {
            method: "POST",
            body: new FormData(formulaireImport),
        });
        const resultat = await reponse.json();
        if (!reponse.ok) {
            throw new Error(resultat.erreur);
        }
        const importation = await suivreImportation(resultat.identifiant);
        if (
            importation.statut === "termine" ||
            importation.statut === "erreur"
        ) {
            viderFileImport();
        }
    } catch (erreur) {
        etapeImport.textContent = `Erreur : ${erreur.message}`;
        boutonValidation.disabled = false;
    }
});
