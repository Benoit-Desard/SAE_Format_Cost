// reset the form when loading the page
document.getElementById("consultation-dropbox-departements").value = ""
document.getElementById("consultation-dropbox-niveaux").value = ""
document.getElementById("consultation-dropbox-parcours").value = ""

function handleNiveauxVisibility() {
    let divNiveaux = document.getElementById("consultation-dropbox-niveaux-div")

    if (document.getElementById("consultation-dropbox-departements").value != "") {
        divNiveaux.style.display = "grid"
    } else {
        divNiveaux.style.display = "none"
    }
}

function handleParcoursVisibility() {
    let divParcours = document.getElementById("consultation-dropbox-parcours-div")

    if (document.getElementById("consultation-dropbox-niveaux").value != "") {
        divParcours.style.display = "grid"
    } else {
        divParcours.style.display = "none"
    }
}

function handleSubmitVisibility() {
    let divSumbitButton = document.getElementById("consultation-sumbit-button-div")

    if (document.getElementById("consultation-dropbox-parcours").value != "") {
        divSumbitButton.style.display = "block"
    } else {
        divSumbitButton.style.display = "none"
    }
}