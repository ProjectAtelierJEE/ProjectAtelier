package com.project.dtos;

import jakarta.validation.constraints.NotBlank;
import java.time.LocalDateTime;

// Tickets JSON échangés avec le frontend pour les ateliers.
public final class AtelierDtos {

    // Formulaire envoyé pour créer ou renommer un atelier.
    public record AtelierIn(
            @NotBlank String titre
    ) {}

    // Fiche d'atelier renvoyée au frontend.
    public record AtelierOut(
            Long id_atelier,
            String titre,
            LocalDateTime date_creation
    ) {}

    // Résumé statistique : nombre total de demandes reçues pour un atelier.
    public record AtelierDemande(
            Long id_atelier,
            String titre,
            int demandes
    ) {}
}
