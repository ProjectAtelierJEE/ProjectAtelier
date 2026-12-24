from app.repositories.base import BaseRepository


class StatsRepository(BaseRepository):
    def remplissage(self) -> list[dict]:
        return self._all(
            """SELECT g.id_groupe, g.nom_groupe, a.titre AS atelier, g.capacite,
                      COUNT(CASE WHEN i.status = 'CONFIRMEE' THEN 1 END) AS confirmees,
                      g.capacite - COUNT(CASE WHEN i.status = 'CONFIRMEE' THEN 1 END) AS places_disponibles,
                      NVL(ROUND(COUNT(CASE WHEN i.status = 'CONFIRMEE' THEN 1 END)
                                / NULLIF(g.capacite, 0) * 100, 1), 0) AS taux_remplissage
               FROM   groupes g
               JOIN   ateliers a ON a.id_atelier = g.id_atelier
               LEFT   JOIN inscriptions i ON i.id_groupe = g.id_groupe
               GROUP  BY g.id_groupe, g.nom_groupe, a.titre, g.capacite
               ORDER  BY g.id_groupe""")

    def ateliers_demandes(self, top: int) -> list[dict]:
        """Demand = CONFIRMEE + ATTENTE requests."""
        return self._all(
            """SELECT a.id_atelier, a.titre, COUNT(i.id_inscription) AS demandes
               FROM   ateliers a
               LEFT   JOIN groupes g ON g.id_atelier = a.id_atelier
               LEFT   JOIN inscriptions i ON i.id_groupe = g.id_groupe
                                         AND i.status IN ('CONFIRMEE', 'ATTENTE')
               GROUP  BY a.id_atelier, a.titre
               ORDER  BY demandes DESC, a.titre
               FETCH  FIRST :nb ROWS ONLY""", {"nb": max(top, 1)})
