package com.project.entities;

import java.time.LocalDateTime;

// Ligne exacte de la table ATELIERS dans Oracle (avec getters et setters).
public class Atelier {
    private Long id_atelier;
    private String titre;
    private LocalDateTime date_creation;

    public Atelier() {}

    public Atelier(Long id_atelier, String titre, LocalDateTime date_creation) {
        this.id_atelier = id_atelier;
        this.titre = titre;
        this.date_creation = date_creation;
    }

    public Long getId_atelier() { return id_atelier; }
    public void setId_atelier(Long id_atelier) { this.id_atelier = id_atelier; }

    public String getTitre() { return titre; }
    public void setTitre(String titre) { this.titre = titre; }

    public LocalDateTime getDate_creation() { return date_creation; }
    public void setDate_creation(LocalDateTime date_creation) { this.date_creation = date_creation; }
}
