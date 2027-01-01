package com.project.dtos;

import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;
import java.time.LocalDateTime;

// Tickets JSON échangés avec le frontend pour les inscriptions et annulations.
public final class InscriptionDtos {

    // Demande envoyée quand un étudiant clique sur "S'inscrire".
    public record InscriptionRequest(
            @NotNull @Positive Long id_etudiant,
            @NotNull @Positive Long id_groupe
    ) {}

    // Demande envoyée pour annuler une inscription existante.
    public record AnnulationRequest(
            @NotNull @Positive Long id_inscription
    ) {}

    // Réponse de la procédure PL/SQL inscrire_etudiant : CONFIRMEE ou EN_ATTENTE.
    public record InscriptionResult(
            String statut
    ) {}

    // Réponse simple contenant un message lisible en français.
    public record MessageOut(
            String message
    ) {}

    // Ligne affichée dans "Mes inscriptions" (position_attente vaut null si confirmé).
    public record MonInscription(
            Long id_inscription,
            Long id_groupe,
            String nom_groupe,
            String atelier,
            LocalDateTime date_atelier,
            String status,
            LocalDateTime date_demande,
            Integer position_attente
    ) {}

    // Ligne affichée côté responsable dans la liste des inscrits d'un groupe.
    public record InscritOut(
            Long id_inscription,
            Long id_etudiant,
            String nom,
            String prenom,
            String email,
            LocalDateTime date_demande,
            Integer position
    ) {}
}
