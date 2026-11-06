const boutons = document.querySelectorAll(".onglets button");

boutons.forEach((bouton) => {
    bouton.addEventListener("click", () => {
      const cible = bouton.dataset.cible;

    document.querySelectorAll(".contenus section").forEach((section) => {
        section.hidden = section.id !== cible;
      });
    boutons.forEach((autreBouton) => {
        autreBouton.classList.remove("actif");
      });
    bouton.classList.add("actif");
    });
  });

