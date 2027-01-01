package com.project.dtos;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Positive;
import java.time.LocalDateTime;

// Tickets JSON échangés avec le frontend pour les groupes et leur remplissage.
public final class GroupeDtos {

    // Formulaire de création d'un groupe (capacité strictement supérieure à 0).
    public record GroupeCreate(
            @NotNull Long id_atelier,
            @NotBlank String nom_groupe,
            @NotNull LocalDateTime date_atelier,
            @NotNull @Positive Integer capacite
    ) {}

    // Formulaire pour modifier uniquement le nombre de places.
    public record CapaciteIn(
            @NotNull @Positive Integer capacite
    ) {}

    // Formulaire pour ouvrir ou fermer un groupe ("OUVERT" ou "FERMEE" uniquement).
    public record GroupeStatusIn(
            @NotNull @Pattern(regexp = "^(OUVERT|FERMEE)$") String status
    ) {}

    // Fiche de groupe affichée côté étudiant avec les places restantes.
    public record GroupeOut(
            Long id_groupe,
            String nom_groupe,
            LocalDateTime date_atelier,
            Integer capacite,
            String status,
            Integer places_disponibles
    ) {}

    // Ligne du tableau de bord responsable avec le taux de remplissage.
    public record GroupeRemplissage(
            Long id_groupe,
            String nom_groupe,
            String atelier,
            Integer capacite,
            Integer confirmees,
            Integer places_disponibles,
            Double taux_remplissage
    ) {}
}
