const fichier = document.getElementById("fichier");
const zoneDepot = document.querySelector(".zone-depot");
const fichiersSelectionnes = document.getElementById("fichiersSelectionnes");
let fichiers = [];

function mettreAJourFichiers(files) {
    const nouveauxFichiers = Array.from(files);
    const nomsExistants = new Set(fichiers.map((file) => file.name));
    fichiers = fichiers.concat(
        nouveauxFichiers.filter((file) => !nomsExistants.has(file.name)),
    );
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
