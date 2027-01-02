// Range ce fichier dans le dossier com/project/rest/entity demandé par l'admin.
package com.project.rest.entity;

// Importe les étiquettes JPA (@Entity, @Table, @Id, @Column) pour relier la classe à Oracle.
import jakarta.persistence.*;
// Importe le type date + heure de Java.
import java.time.LocalDateTime;

// Dit à JPA que cette classe représente une table de la base de données.
@Entity
// Donne le nom exact de la table dans Oracle : ATELIERS.
@Table(name = "ATELIERS" , schema = "PROJECTATELIERDB")
// Déclare la classe publique Atelier (un thème du samedi, ex. Impression 3D).
public class Atelier {

    // Indique que ce champ est la clé primaire (le numéro unique de chaque atelier).
    @Id
    // Laisse Oracle fabriquer ce numéro automatiquement (1, 2, 3...).
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    // Relie ce champ à la colonne ID_ATELIER dans Oracle.
    @Column(name = "ID_ATELIER")
    // Stocke le numéro de l'atelier (Long accepte null avant l'enregistrement).
    private Long idAtelier;

    // Relie à la colonne TITRE, obligatoire (nullable = false), 200 caractères max.
    @Column(name = "TITRE", nullable = false, length = 200)
    // Stocke le nom de l'atelier.
    private String titre;

    // Relie ce champ à la colonne DATE_CREATION dans Oracle.
    @Column(name = "DATE_CREATION")
    // Stocke la date et l'heure de création de l'atelier.
    private LocalDateTime dateCreation;

    // Constructeur vide exigé par JPA pour fabriquer l'objet en lisant la base.
    protected Atelier() { }

    // Permet de lire le numéro de l'atelier.
    public Long getIdAtelier() { return idAtelier; }
    // Permet de lire le titre de l'atelier.
    public String getTitre() { return titre; }
    // Permet de lire la date de création de l'atelier.
    public LocalDateTime getDateCreation() { return dateCreation; }

    // Permet de modifier le numéro de l'atelier.
    public void setIdAtelier(Long idAtelier) { this.idAtelier = idAtelier; }
    // Permet de modifier le titre de l'atelier.
    public void setTitre(String titre) { this.titre = titre; }
    // Permet de modifier la date de création de l'atelier.
    public void setDateCreation(LocalDateTime dateCreation) { this.dateCreation = dateCreation; }
}
