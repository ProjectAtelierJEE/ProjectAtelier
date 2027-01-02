// Range ce fichier dans le dossier com/project/rest/entity demandé par l'admin.
package com.project.rest.entity;

// Importe les étiquettes JPA (@Entity, @Table, @Id, @Column) pour relier la classe à Oracle.
import jakarta.persistence.*;
// Importe le type date + heure de Java.
import java.time.LocalDateTime;

// Dit à JPA que cette classe représente une table de la base de données.
@Entity
// Donne le nom exact de la table dans Oracle : GROUPES.
@Table(name = "GROUPES" ,schema = "PROJECTATELIERDB")
// Déclare la classe publique Groupe (une séance d'un atelier avec un nombre de places).
public class Groupe {

    // Indique que ce champ est la clé primaire (le numéro unique du groupe).
    @Id
    // Laisse Oracle fabriquer ce numéro automatiquement.
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    // Relie ce champ à la colonne ID_GROUPE dans Oracle.
    @Column(name = "ID_GROUPE")
    // Stocke le numéro du groupe.
    private Long idGroupe;

    // Relie à la colonne ID_ATELIER (obligatoire : chaque groupe appartient à un atelier).
    @Column(name = "ID_ATELIER", nullable = false)
    // Stocke le numéro de l'atelier parent.
    private Long idAtelier;

    // Relie à la colonne NOM_GROUPE, obligatoire, 100 caractères max.
    @Column(name = "NOM_GROUPE", nullable = false, length = 100)
    // Stocke le nom affiché du groupe (ex. Groupe 1).
    private String nomGroupe;

    // Relie ce champ à la colonne DATE_ATELIER dans Oracle.
    @Column(name = "DATE_ATELIER")
    // Stocke la date et l'heure de la séance du samedi.
    private LocalDateTime dateAtelier;

    // Relie à la colonne CAPACITE (obligatoire : nombre maximum de places confirmées).
    @Column(name = "CAPACITE", nullable = false)
    // Stocke le nombre maximum de places du groupe.
    private Integer capacite;

    // Relie à la colonne STATUS, obligatoire, 20 caractères max.
    @Column(name = "STATUS", nullable = false, length = 20)
    // Stocke l'état du groupe : "OUVERT" ou "FERMEE".
    private String status;

    // Constructeur vide exigé par JPA pour fabriquer l'objet en lisant la base.
    protected Groupe() { }

    // Permet de lire le numéro du groupe.
    public Long getIdGroupe() { return idGroupe; }
    // Permet de lire le numéro de l'atelier parent.
    public Long getIdAtelier() { return idAtelier; }
    // Permet de lire le nom du groupe.
    public String getNomGroupe() { return nomGroupe; }
    // Permet de lire la date de la séance.
    public LocalDateTime getDateAtelier() { return dateAtelier; }
    // Permet de lire la capacité maximale.
    public Integer getCapacite() { return capacite; }
    // Permet de lire l'état du groupe ("OUVERT" ou "FERMEE").
    public String getStatus() { return status; }

    // Permet de modifier le numéro du groupe.
    public void setIdGroupe(Long idGroupe) { this.idGroupe = idGroupe; }
    // Permet de modifier le numéro de l'atelier parent.
    public void setIdAtelier(Long idAtelier) { this.idAtelier = idAtelier; }
    // Permet de modifier le nom du groupe.
    public void setNomGroupe(String nomGroupe) { this.nomGroupe = nomGroupe; }
    // Permet de modifier la date de la séance.
    public void setDateAtelier(LocalDateTime dateAtelier) { this.dateAtelier = dateAtelier; }
    // Permet de modifier la capacité maximale.
    public void setCapacite(Integer capacite) { this.capacite = capacite; }
    // Permet de modifier l'état du groupe ("OUVERT" ou "FERMEE").
    public void setStatus(String status) { this.status = status; }
}
