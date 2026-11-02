```

@startuml
left to right direction

actor "Utilisateur" as u
actor "Server" as s

rectangle "Application Form@Cost'O" {
    usecase "Aller sur la page\n"/connexion/"" as gotoConnex
    usecase "Se connecter" as login
    usecase "Verifier les informations\nde connection" as verifLogin
    usecase "Donner un token\nde connexion" as loginToken
    usecase "Sauvegarder le token" as saveLoginToken
    usecase "Se deconnecter" as logout
    usecase "Supprimer le token" as deleteLoginToken
    
    usecase "Aller sur la page\n"/consultation/"" as gotoConsult
    usecase "Récupérer les données\ndes différents départements" as getDepConsult
    usecase "Récupérer les données\ndes différents niveaux" as getLvlConsult
    usecase "Récupérer les données\ndes différents parcours" as getParcoursConsult
    usecase "Choisir un département" as chooseDepConsult
    usecase "Choisir un niveau" as chooseLvlConsult
    usecase "Choisir un parcours" as chooseParcConsult
    usecase "Rechercher avec les\ndonnées sélectionnées" as searchConsult
    usecase "Envoie sur la page\n"/consultation/search/"\navec les données de\nla recherche" as gotoConsultationSearch
    usecase "Appuie sur le bouton\n"modifier" à côté d'une\nressource ou compétence" as searchBtnEdit
    usecase "Modifie les données de\nla ressource / compétence" as searchBtnEditModify
    usecase "Envoies les modifications\nau serveur et\nmodifie l'affichage" as searchBtnEditSendServer
    usecase "Appuie sur le bouton\n"supprimer" à côté d'une ressource" as searchBtnDelete
    usecase "Supprime la ressource\ndans la base de données\net met à jour l'affichage" as searchBtnDeleteSendServer
    
    usecase "Aller sur la page\n"/m3c/"" as gotoM3c
    usecase "Télécharger un template de M3C" as m3cTemplate
    usecase "Télécharger les M3C\nsauvegardés du serveur" as m3cDownload
    
    usecase "Aller sur la page\n"/m3c/create/"" as gotoM3cCreate
    usecase "Créer un nouveau M3C" as createNewM3c
    usecase "Ajouter une ressource" as addM3cRessource
    usecase "Définir le numéro\nde ressource" as addM3cRessourceNPN
    usecase "Définir le nom\nde la ressource" as addM3cRessourceName
    usecase "Définir la nature\nde de la ressource ou\nde la compétence" as addM3cNature
    usecase "Définir la description\nde la ressource" as addM3cRessourceDescription
    usecase "Définir le code CNU\nde la ressoruce" as addM3cRessourceCNU
    usecase "Définir si participe aux charges" as addM3cCharges
    usecase "Définir la ressource\nest mutualisée" as addM3cRessourceMutalisee
    usecase "Définir le nombre d'heure" as addM3cRessourceHeures
    usecase "Définir les heures de CM pour\nles étudiant.e.s non alternant.e.s" as addM3cRessourceHeuresCM
    usecase "Définir les heures de CM pour\nles alternant.e.s" as addM3cRessourceHeuresCMAlt
    usecase "Définir les heures de TD pour\nles étudiant.e.s non alternant.e.s" as addM3cRessourceHeuresTD
    usecase "Définir les heures de TD pour\nles alternant.e.s" as addM3cRessourceHeuresTDAlt
    usecase "Définir les heures de TP pour\nles étudiant.e.s non alternant.e.s" as addM3cRessourceHeuresTP
    usecase "Définir les heures de TP pour\nles alternant.e.s" as addM3cRessourceHeuresTPAlt
    usecase "Définir les heures estimées d'autonomie\nBUAU pour les étudiant.e.s non alternant.e.s" as addM3cRessourceHeuresBUAU
    usecase "Définir les heures estimées d'autonomie\nBUAU pour les alternant.e.s" as addM3cRessourceHeuresBUAUAlt
    usecase "Ajouter un coefficient\nen fonction du nombre\nde compétences" as addM3cRessourceCoef
    usecase "Définir si la ressource\ns'évalue en contrôle continu\nou en contrôle terminal" as addM3cRessourceCCouCT
    usecase "Définir la nature de\nl'épreuve s'il y en a une" as addM3cRessourceEpreuve
    usecase "Définir la durée de\nl'épreuve s'il y en a une" as addM3cRessourceEpreuveDuree
    usecase "Ajouter une remarque" as addM3cRessourceRemarque
    usecase "Ajouter une compétence" as addM3cCompetence
    usecase "Définir les coefficients\nECTS des compétences" as addM3cCompetenceECTS
    usecase "Ajouter les données\nau serveur" as addM3cSendToServer
    
    usecase "Aller sur la page\n"/m3c/upload/"" as gotoM3cUpload
    usecase "Choisir un fichier" as m3cUploadChooseFile
    usecase "Envoyer le fichier\nau serveur" as m3cUploadSendFile
}

u -down-> gotoConnex
login .right.> gotoConnex: extends \n {si l'utilisateur\nn'est pas connecté}
login .down.> verifLogin: include
verifLogin -down-> s
verifLogin .down.> loginToken: include
loginToken .down.> saveLoginToken: include
saveLoginToken -down-> s
logout .up.> gotoConnex: extends \n {si l'utilisateur\n est connecté}
logout .down.> deleteLoginToken: include\n
deleteLoginToken --> s

gotoConsult .up.> gotoConnex: extends \n{si l'utilisateur\na un token valide}
gotoConsult .down.> getDepConsult: include
gotoConsult .down.> getLvlConsult: include
gotoConsult .down.> getParcoursConsult: include
getDepConsult -down-> s
getLvlConsult -down-> s
getParcoursConsult -down-> s
chooseDepConsult .up.> searchConsult: extends
chooseLvlConsult .up.> searchConsult: extends
chooseParcConsult .right.> searchConsult: extends
searchConsult .down.> gotoConsult: extends
searchConsult --> s
searchConsult .right.> gotoConsultationSearch: include
searchBtnEdit .up.> gotoConsultationSearch : extends
searchBtnEdit .down.> searchBtnEditModify: include
searchBtnEditModify .down.> searchBtnEditSendServer: include
searchBtnEditSendServer --> s
searchBtnDelete .up.> gotoConsultationSearch: extends
searchBtnDelete .down.> searchBtnDeleteSendServer: include
searchBtnDeleteSendServer --> s

gotoM3c .up.> gotoConnex: extends
m3cTemplate .up.> gotoM3c: extends
m3cDownload .up.> gotoM3c: extends \n{si l'utilisateur a\nun token valide}

gotoM3cCreate .up.> gotoConnex: extends \n{si l'utilisateur a\nun token valide}
gotoM3cCreate .down.> gotoM3c: extends \n{si l'utilisateur a\nun token valide}
createNewM3c .down.> gotoM3cCreate: extends
createNewM3c ..> addM3cRessource: include \n{au moins une}
addM3cRessource .down.> addM3cRessourceNPN: include
addM3cRessource .right.> addM3cRessourceName: include
addM3cRessource .up.> addM3cNature: include
addM3cRessourceDescription .down.> addM3cNature: extends \n{si la ressource\nest de type EC}
addM3cRessource .up.> addM3cRessourceCNU: include
addM3cRessource .up.> addM3cCharges: include
addM3cRessource .down.> addM3cRessourceMutalisee: include
addM3cRessource .down.> addM3cRessourceHeures: include
addM3cRessourceHeuresCM -down-|> addM3cRessourceHeures
addM3cRessourceHeuresCMAlt -down-|> addM3cRessourceHeures
addM3cRessourceHeuresTD -right-|> addM3cRessourceHeures
addM3cRessourceHeuresTDAlt -left-|> addM3cRessourceHeures
addM3cRessourceHeuresTP -up-|> addM3cRessourceHeures
addM3cRessourceHeuresTPAlt -up-|> addM3cRessourceHeures
addM3cRessourceHeuresBUAU -up-|> addM3cRessourceHeures
addM3cRessourceHeuresBUAUAlt -up-|> addM3cRessourceHeures
addM3cRessource .down.> addM3cRessourceCoef: include
addM3cRessource .up.> addM3cRessourceCCouCT: include
addM3cRessource .up.> addM3cRessourceEpreuve: include
addM3cRessource .up.> addM3cRessourceEpreuveDuree: include
addM3cRessource .left.> addM3cRessourceRemarque: include
createNewM3c .right.> addM3cCompetence: include
addM3cCompetence .down.> addM3cCharges: include
addM3cCompetence .down.> addM3cCompetenceECTS: incldue
addM3cCompetence ..> addM3cNature: include
addM3cSendToServer .down.> createNewM3c: extends
addM3cSendToServer -right-> s

gotoM3cUpload .down.> gotoConnex: extends \n{si l'utilisateur\na un token valide}
m3cUploadChooseFile .right.> gotoM3cUpload: extends
m3cUploadChooseFile .left.> m3cUploadSendFile: include
m3cUploadSendFile --> s

@enduml
```