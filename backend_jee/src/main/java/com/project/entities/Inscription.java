package com.project.entities;

import java.time.LocalDateTime;

// Ligne exacte de la table INSCRIPTIONS dans Oracle (avec getters et setters).
public class Inscription {
    private Long id_inscription;
    private Long id_etudiant;
    private Long id_groupe;
    private String status;
    private LocalDateTime date_demande;

    public Inscription() {}

    public Inscription(Long id_inscription, Long id_etudiant, Long id_groupe,
                       String status, LocalDateTime date_demande) {
        this.id_inscription = id_inscription;
        this.id_etudiant = id_etudiant;
        this.id_groupe = id_groupe;
        this.status = status;
        this.date_demande = date_demande;
    }

    public Long getId_inscription() { return id_inscription; }
    public void setId_inscription(Long id_inscription) { this.id_inscription = id_inscription; }

    public Long getId_etudiant() { return id_etudiant; }
    public void setId_etudiant(Long id_etudiant) { this.id_etudiant = id_etudiant; }

    public Long getId_groupe() { return id_groupe; }
    public void setId_groupe(Long id_groupe) { this.id_groupe = id_groupe; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public LocalDateTime getDate_demande() { return date_demande; }
    public void setDate_demande(LocalDateTime date_demande) { this.date_demande = date_demande; }
}
