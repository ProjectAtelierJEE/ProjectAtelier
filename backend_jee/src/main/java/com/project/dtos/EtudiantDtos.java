package com.project.dtos;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

// Tickets JSON échangés avec le frontend pour les comptes étudiants.
public final class EtudiantDtos {

    // Formulaire de modification du profil (sans mot de passe).
    public record EtudiantUpdate(
            @NotBlank String nom,
            @NotBlank String prenom,
            @NotBlank @Pattern(regexp = "^[^@\\s]+@[^@\\s]+$") String email,
            @NotBlank String filiere
    ) {}

    // Formulaire de création de compte : mot de passe de 8 caractères minimum.
    public record EtudiantCreate(
            @NotBlank String nom,
            @NotBlank String prenom,
            @NotBlank @Pattern(regexp = "^[^@\\s]+@[^@\\s]+$") String email,
            @NotBlank String filiere,
            @NotBlank @Size(min = 8) String password
    ) {}

    // Formulaire envoyé au moment de la connexion.
    public record EtudiantLogin(
            @NotBlank String email,
            @NotBlank String password
    ) {}

    // Fiche renvoyée au frontend : le mot de passe est volontairement retiré.
    public record EtudiantOut(
            Long id_etudiant,
            String nom,
            String prenom,
            String email,
            String filiere
    ) {}
}
