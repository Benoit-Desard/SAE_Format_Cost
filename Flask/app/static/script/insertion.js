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
const nombreFichiers = document.getElementById("nombreFichiers");

/**
 * Vérifie qu'un fichier possède une extension Excel autorisée.
 *
 * @param {File} file Fichier à contrôler.
 * @returns {boolean} Vrai si le fichier est au format Excel accepté.
 */
function estFichierExcel(file) {
    const nom = file.name.toLowerCase();
    return extensionsExcel.some((extension) => nom.endsWith(extension));
}

/**
 * Ajoute les nouveaux fichiers Excel sélectionnés ou déposés.
 *
 * Les fichiers portant un nom déjà présent dans la sélection sont ignorés.
 *
 * @param {FileList|File[]} files Fichiers à ajouter à la sélection.
 * @returns {void}
 */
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

/**
 * Affiche la liste des fichiers sélectionnés et leurs boutons de suppression.
 *
 * @returns {void}
 */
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
    nombreFichiers.hidden = fichiers.length === 0;
    nombreFichiers.textContent =
    fichiers.length === 1
        ? "1 fichier sélectionné"
        : `${fichiers.length} fichiers sélectionnés`;   
}

fichier.addEventListener("change", () => {
    mettreAJourFichiers(fichier.files);
});

zoneDepot.addEventListener("dragenter", (event) => {
    event.preventDefault();
    zoneDepot.classList.add("zone-active");
});

zoneDepot.addEventListener("dragover", (event) => {
    event.preventDefault();
    zoneDepot.classList.add("zone-active");
});


zoneDepot.addEventListener("dragleave", () => {
    zoneDepot.classList.remove("zone-active");
});

zoneDepot.addEventListener("drop", (event) => {
    event.preventDefault();
    zoneDepot.classList.remove("zone-active");
    mettreAJourFichiers(event.dataTransfer.files);
});

/**
 * Synchronise l'élément input avec la liste interne des fichiers sélectionnés.
 *
 * @returns {void}
 */
function synchroniserInput() {
    const dataTransfer = new DataTransfer();
    fichiers.forEach((file) => dataTransfer.items.add(file));
    fichier.files = dataTransfer.files;
}

/**
 * Vide la sélection de fichiers et réinitialise son affichage.
 *
 * @returns {void}
 */
function viderFileImport() {
    fichiers = [];
    synchroniserInput();
    afficherFichiers();
}

/**
 * Suit périodiquement l'avancement d'une importation.
 *
 * La fonction met à jour la barre de progression et affiche les résultats
 * lorsque le traitement est terminé ou qu'une erreur survient.
 *
 * @param {string} identifiant Identifiant de l'importation à suivre.
 * @returns {Promise<Object>} État final de l'importation.
 * @throws {Error} Si l'état de progression ne peut pas être récupéré.
 */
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
        progressionImport.classList.add("import-termine");
        afficherResultats(importation);
        boutonValidation.disabled = false;
        boutonValidation.textContent = "Importer";
        if (importation.statut === "erreur") {
            etapeImport.textContent = `Erreur : ${importation.etape}`;
        }
        return importation;
    }

    return new Promise((resolve) => {
        window.setTimeout(() => suivreImportation(identifiant).then(resolve),500,);
    });
}

/**
 * Affiche les résultats d'importation en regroupant les feuilles par fichier.
 *
 * Un fichier valide produit une seule notification. Pour un fichier invalide,
 * les feuilles en erreur sont affichées dans le détail de la notification.
 *
 * @param {Object} importation Données d'importation retournées par le serveur.
 * @param {Array<Object>} importation.resultats Résultats obtenus pour les feuilles.
 * @returns {void}
 */
function afficherResultats(importation) {
    resultatsImport.replaceChildren();

    const resultatsParFichier = new Map();
    importation.resultats.forEach((resultat) => {
        const resultatsFichier = resultatsParFichier.get(resultat.fichier) || [];
        resultatsFichier.push(resultat);
        resultatsParFichier.set(resultat.fichier, resultatsFichier);
    });

    resultatsParFichier.forEach((resultatsFichier, fichier) => {
        const fichierValide = resultatsFichier.every((resultat) => resultat.valide);
        const ligne = document.createElement("div");
        ligne.className = fichierValide
            ? "resultat-valide"
            : "resultat-invalide";

        const titre = document.createElement("p");
        titre.className = "titre-resultat";
        titre.textContent = `${fichierValide ? "✅" : "❌"} ${fichier} : ${
            fichierValide ? "Fichier validé." : "Fichier non validé."
        }`;
        ligne.append(titre);

        if (!fichierValide) {
            const details = document.createElement("ul");
            details.className = "details-resultat";
            resultatsFichier
                .filter((resultat) => !resultat.valide)
                .forEach((resultat) => {
                    const detail = document.createElement("li");
                    const feuille = document.createElement("strong");
                    feuille.textContent = resultat.feuille || "Fichier";

                    const message = document.createElement("span");
                    message.textContent = resultat.message;

                    detail.append(feuille, message);
                    details.append(detail);
                });
            ligne.append(details);
        }

        resultatsImport.append(ligne);
    });
    resultatsImport.hidden = importation.resultats.length === 0;

    const nombreValides = [...resultatsParFichier.values()].filter(
    (resultatsFichier) =>
        resultatsFichier.every((resultat) => resultat.valide),
    ).length;

    const nombreInvalides = resultatsParFichier.size - nombreValides;
    const resume = document.createElement("p");
    resume.className = "resume-resultats";
    resume.textContent = `${nombreValides} fichier(s) valide(s), ${nombreInvalides} fichier(s) en erreur`;
    resultatsImport.append(resume);
}

/**
 * Lance l'importation des fichiers sélectionnés et initialise son suivi.
 *
 * @param {SubmitEvent} event Événement de soumission du formulaire.
 * @returns {Promise<void>}
 */
formulaireImport.addEventListener("submit", async (event) => {
    event.preventDefault();
    boutonValidation.disabled = true;
    boutonValidation.textContent = "Importation...";
    progressionImport.hidden = false;
    progressionImport.classList.remove("import-termine");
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
        progressionImport.classList.add("import-termine");
        etapeImport.textContent = `Erreur : ${erreur.message}`;
        boutonValidation.disabled = false;
        boutonValidation.textContent = "Importer";
    }
});