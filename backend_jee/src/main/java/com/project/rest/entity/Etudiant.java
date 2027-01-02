// Range ce fichier dans le dossier com/project/rest/entity demandé par l'admin.
package com.project.rest.entity;

// Importe les étiquettes JPA (@Entity, @Table, @Id, @Column) pour relier la classe à Oracle.
import jakarta.persistence.*;

// Dit à JPA que cette classe représente une table de la base de données.
@Entity
// Donne le nom exact de la table dans Oracle : ETUDIANTS.
@Table(name = "ETUDIANTS" , schema = "PROJECTATELIERDB")
// Déclare la classe publique Etudiant (une ligne par étudiant inscrit sur la plateforme).
public class Etudiant {

    // Indique que ce champ est la clé primaire (le numéro unique de l'étudiant).
    @Id
    // Laisse Oracle fabriquer ce numéro automatiquement.
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    // Relie ce champ à la colonne ID_ETUDIANT dans Oracle.
    @Column(name = "ID_ETUDIANT")
    // Stocke l'identifiant numérique de l'étudiant.
    private Long idEtudiant;

    // Relie à la colonne NOM, obligatoire, 100 caractères max.
    @Column(name = "NOM", nullable = false, length = 100)
    // Stocke le nom de famille de l'étudiant.
    private String nom;

    // Relie à la colonne PRENOM, obligatoire, 100 caractères max.
    @Column(name = "PRENOM", nullable = false, length = 100)
    // Stocke le prénom de l'étudiant.
    private String prenom;

    // Relie à la colonne EMAIL, obligatoire, 200 caractères max.
    @Column(name = "EMAIL", nullable = false, length = 200)
    // Stocke l'adresse e-mail de l'étudiant.
    private String email;

    // Relie à la colonne FILIERE (facultative), 100 caractères max.
    @Column(name = "FILIERE", length = 100)
    // Stocke la filière d'études de l'étudiant.
    private String filiere;

    // Relie à la colonne PASSWORD_HASH, 255 caractères max (mot de passe chiffré).
    @Column(name = "PASSWORD_HASH", length = 255)
    // Garde le mot de passe chiffré côté serveur (jamais renvoyé dans EtudiantOut).
    private String passwordHash;

    // Constructeur vide exigé par JPA pour fabriquer l'objet en lisant la base.
    protected Etudiant() { }

    // Permet de lire le numéro de l'étudiant.
    public Long getIdEtudiant() { return idEtudiant; }
    // Permet de lire le nom de famille.
    public String getNom() { return nom; }
    // Permet de lire le prénom.
    public String getPrenom() { return prenom; }
    // Permet de lire l'adresse e-mail.
    public String getEmail() { return email; }
    // Permet de lire la filière.
    public String getFiliere() { return filiere; }
    // Permet de lire le mot de passe chiffré (usage interne uniquement).
    public String getPasswordHash() { return passwordHash; }

    // Permet de modifier le numéro de l'étudiant.
    public void setIdEtudiant(Long idEtudiant) { this.idEtudiant = idEtudiant; }
    // Permet de modifier le nom de famille.
    public void setNom(String nom) { this.nom = nom; }
    // Permet de modifier le prénom.
    public void setPrenom(String prenom) { this.prenom = prenom; }
    // Permet de modifier l'adresse e-mail.
    public void setEmail(String email) { this.email = email; }
    // Permet de modifier la filière.
    public void setFiliere(String filiere) { this.filiere = filiere; }
    // Permet de modifier le mot de passe chiffré.
    public void setPasswordHash(String passwordHash) { this.passwordHash = passwordHash; }
}
