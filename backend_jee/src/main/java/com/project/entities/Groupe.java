package com.project.entities;

import java.time.LocalDateTime;

// Ligne exacte de la table GROUPES dans Oracle (une séance rattachée à un atelier).
public record Groupe(
        Long id_groupe,
        Long id_atelier,
        String nom_groupe,
        LocalDateTime date_atelier,
        Integer capacite,
        String status          // "OUVERT" ou "FERMEE"
) {}
