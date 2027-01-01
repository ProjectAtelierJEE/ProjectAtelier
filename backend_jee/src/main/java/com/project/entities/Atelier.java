package com.project.entities;

import java.time.LocalDateTime;

// Ligne exacte de la table ATELIERS dans Oracle (un thème du samedi, ex. Impression 3D).
public record Atelier(
        Long id_atelier,
        String titre,
        LocalDateTime date_creation
) {}
