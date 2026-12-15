# 🎬 Johan's Cinema — Personal Movie Tracker & Watchlist Roulette

Une application web statique inspirée de **Letterboxd** permettant de gérer sa watchlist, d'enregistrer ses films vus avec notes et critiques, de visualiser ses statistiques cinéma et de tirer au sort son prochain film grâce à une **roulette interactive**.

🔗 **Profil Letterboxd :** [letterboxd.com/Johan_byr](https://letterboxd.com/Johan_byr/)  
🌐 **Démo en ligne (GitHub Pages) :** `https://JohanByr.github.io/nom-du-depot/`

---

## ✨ Fonctionnalités

- **🎡 Roulette Watchlist Interactive :** Tirage au sort animé parmi les films de la watchlist avec effets sonores (Web Audio API), confettis, filtrage des films inclus/exclus et ajout rapide de nouveaux titres.
- **🎞️ Gestion de Watchlist & Journal :** Passage d'un film de *À voir* à *Vu* en un clic, notation par demi-étoiles (`0.5` à `5 ★`), date de visionnage et ajout de critiques personnelles.
- **🖼️ Récupération automatique des affiches HD :** Intégration de l'API **TMDB (The Movie Database)** pour charger automatiquement les affiches, années de sortie et métadonnées.
- **📊 Statistiques Cinéma :** Graphiques dynamiques (Chart.js) affichant la répartition des notes et l'historique des visionnages.
- **📥 Import / Export Letterboxd :** Importation directe des fichiers CSV exportés depuis Letterboxd (`watchlist.csv`, `watched.csv`, `ratings.csv`, `reviews.csv`) et sauvegarde au format `movies.json` pour un hébergement 100 % statique.

---

## 🛠️ Technologies utilisées

- **Frontend :** HTML5, CSS3 (Dark Mode inspiré de Letterboxd), JavaScript (Vanilla ES6+)
- **Librairies CDN :**
  - [PapaParse](https://www.papaparse.com/) — Lecture et parsing des exports CSV Letterboxd
  - [Chart.js](https://www.chartjs.org/) — Visualisation des statistiques
  - [Canvas Confetti](https://github.com/catdad/canvas-confetti) — Animations lors du tirage de la roulette
- **API externe :** [TMDB API](https://developer.themoviedb.org/) (affiches et informations des films)
- **Hébergement :** GitHub Pages

---

## 🚀 Installation & Déploiement sur GitHub Pages

1. **Cloner ou forker le dépôt :**
   ```bash
   git clone [https://github.com/JohanByr/nom-du-depot.git](https://github.com/JohanByr/nom-du-depot.git)
