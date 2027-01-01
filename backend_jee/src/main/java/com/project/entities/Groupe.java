package com.project.entities;

import java.time.LocalDateTime;

// Ligne exacte de la table GROUPES dans Oracle (avec getters et setters).
public class Groupe {
    private Long id_groupe;
    private Long id_atelier;
    private String nom_groupe;
    private LocalDateTime date_atelier;
    private Integer capacite;
    private String status; // "OUVERT" ou "FERMEE"

    public Groupe() {}

    public Groupe(Long id_groupe, Long id_atelier, String nom_groupe,
                  LocalDateTime date_atelier, Integer capacite, String status) {
        this.id_groupe = id_groupe;
        this.id_atelier = id_atelier;
        this.nom_groupe = nom_groupe;
        this.date_atelier = date_atelier;
        this.capacite = capacite;
        this.status = status;
    }

    public Long getId_groupe() { return id_groupe; }
    public void setId_groupe(Long id_groupe) { this.id_groupe = id_groupe; }

    public Long getId_atelier() { return id_atelier; }
    public void setId_atelier(Long id_atelier) { this.id_atelier = id_atelier; }

    public String getNom_groupe() { return nom_groupe; }
    public void setNom_groupe(String nom_groupe) { this.nom_groupe = nom_groupe; }

    public LocalDateTime getDate_atelier() { return date_atelier; }
    public void setDate_atelier(LocalDateTime date_atelier) { this.date_atelier = date_atelier; }

    public Integer getCapacite() { return capacite; }
    public void setCapacite(Integer capacite) { this.capacite = capacite; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
}
