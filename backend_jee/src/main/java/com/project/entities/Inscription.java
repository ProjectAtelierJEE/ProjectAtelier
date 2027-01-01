package com.project.entities;

import java.time.LocalDateTime;

// Ligne exacte de la table INSCRIPTIONS dans Oracle (la demande d'un étudiant pour un groupe).
public record Inscription(
        Long id_inscription,
        Long id_etudiant,
        Long id_groupe,
        String status,
        LocalDateTime date_demande
) {}
