package com.project.entities;

// Ligne exacte de la table ETUDIANTS dans Oracle (garde le mot de passe chiffré en interne).
public record Etudiant(
        Long id_etudiant,      // null tant qu'Oracle n'a pas encore créé le numéro
        String nom,
        String prenom,
        String email,
        String filiere,
        String password_hash   // jamais renvoyé dans les réponses JSON
) {}
