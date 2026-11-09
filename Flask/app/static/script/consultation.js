document.addEventListener("DOMContentLoaded", function () {

    const tabCours = document.getElementById("tab-cours");
    const tabCompetance = document.getElementById("tab-competance");

    function updateContent() {
        const courIsChecked = tabCours.checked;

        document.querySelector("#content_cours").style.display =
            courIsChecked ? "block" : "none";

        document.querySelector("#content_competance").style.display =
            courIsChecked ? "none" : "block";
    }

    updateContent();

    tabCours.addEventListener("change", updateContent);
    tabCompetance.addEventListener("change", updateContent);

});