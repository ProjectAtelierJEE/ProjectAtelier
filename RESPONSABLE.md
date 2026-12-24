# Espace responsable

1. Utilisez la base Oracle du projet avec ses tables, procédures, la fonction place_disponible et la colonne password_hash. Vérifiez les droits de lecture et de création du compte étudiant et les droits de modification et suppression du compte principal.
2. Copiez .env.example vers .env et renseignez les paramètres Oracle. Définissez RESPONSABLE_KEY avec une clé aléatoire privée, par exemple générée avec `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Gardez .env hors du dépôt et ne mettez jamais cette clé dans VITE_API_URL ou dans le code React.
3. Lancez `docker compose up --build` à la racine. Sans Docker, exportez les variables dans le shell du serveur, installez requirements.txt puis lancez `python -m uvicorn app.main:app --port 8000`.
4. Dans fablab-frontend, utilisez Node 22, puis `npm ci` et `npm run dev`. Ouvrez http://localhost:5173 et sélectionnez Responsable. Déconnectez d’abord tout compte étudiant actif.
5. Saisissez la clé. Elle reste en mémoire jusqu’à la déconnexion ou au rechargement. Sans clé configurée, la gestion est désactivée. Les appels de gestion utilisent l’en-tête Authorization avec le schéma Bearer. Les inscriptions publiques des étudiants restent disponibles.

La suppression d’un atelier supprime également ses groupes vides. Tout historique d’inscription empêche la suppression du groupe, de l’atelier ou de l’étudiant concerné. Une modification du profil étudiant conserve son mot de passe.

Pour un déploiement distant, utilisez HTTPS, adaptez les origines CORS dans app/main.py et définissez VITE_API_URL avant la compilation. Les routes étudiantes historiques utilisent encore un identifiant étudiant sans session vérifiée pour les inscriptions. Sécurisez ces routes avant toute exposition publique.

Les tests utilisent des doublures sans connexion Oracle. Exécutez `python -m pip install -r requirements-dev.txt` puis `python -m pytest`.
