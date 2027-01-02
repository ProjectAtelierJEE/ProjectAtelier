// Range ce fichier dans le dossier com/project/rest/entity demandé par l'admin.
package com.project.rest.entity;

// Importe les étiquettes JPA (@Entity, @Table, @Id, @Column) pour relier la classe à Oracle.
import jakarta.persistence.*;
// Importe le type date + heure de Java.
import java.time.LocalDateTime;

// Dit à JPA que cette classe représente une table de la base de données.
@Entity
// Donne le nom exact de la table dans Oracle : INSCRIPTIONS.
@Table(name = "INSCRIPTIONS" , schema = "PROJECTATELIERDB")
// Déclare la classe publique Inscription (la demande d'un étudiant pour un groupe).
public class Inscription {

    // Indique que ce champ est la clé primaire (le numéro unique de la demande).
    @Id
    // Laisse Oracle fabriquer ce numéro automatiquement.
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    // Relie ce champ à la colonne ID_INSCRIPTION dans Oracle.
    @Column(name = "ID_INSCRIPTION")
    // Stocke le numéro de l'inscription.
    private Long idInscription;

    // Relie à la colonne ID_ETUDIANT (obligatoire : qui demande la place).
    @Column(name = "ID_ETUDIANT", nullable = false)
    // Stocke le numéro de l'étudiant concerné.
    private Long idEtudiant;

    // Relie à la colonne ID_GROUPE (obligatoire : quel groupe est demandé).
    @Column(name = "ID_GROUPE", nullable = false)
    // Stocke le numéro du groupe demandé.
    private Long idGroupe;

    // Relie à la colonne STATUS, obligatoire, 20 caractères max.
    @Column(name = "STATUS", nullable = false, length = 20)
    // Stocke l'état de la demande (confirmée, en attente ou annulée).
    private String status;

    // Relie ce champ à la colonne DATE_DEMANDE dans Oracle.
    @Column(name = "DATE_DEMANDE")
    // Stocke la date et l'heure d'arrivée de la demande (sert à ordonner la file d'attente).
    private LocalDateTime dateDemande;

    // Constructeur vide exigé par JPA pour fabriquer l'objet en lisant la base.
    protected Inscription() { }

    // Permet de lire le numéro de l'inscription.
    public Long getIdInscription() { return idInscription; }
    // Permet de lire le numéro de l'étudiant.
    public Long getIdEtudiant() { return idEtudiant; }
    // Permet de lire le numéro du groupe.
    public Long getIdGroupe() { return idGroupe; }
    // Permet de lire le statut de la demande.
    public String getStatus() { return status; }
    // Permet de lire la date de la demande.
    public LocalDateTime getDateDemande() { return dateDemande; }

    // Permet de modifier le numéro de l'inscription.
    public void setIdInscription(Long idInscription) { this.idInscription = idInscription; }
    // Permet de modifier le numéro de l'étudiant.
    public void setIdEtudiant(Long idEtudiant) { this.idEtudiant = idEtudiant; }
    // Permet de modifier le numéro du groupe.
    public void setIdGroupe(Long idGroupe) { this.idGroupe = idGroupe; }
    // Permet de modifier le statut de la demande.
    public void setStatus(String status) { this.status = status; }
    // Permet de modifier la date de la demande.
    public void setDateDemande(LocalDateTime dateDemande) { this.dateDemande = dateDemande; }
}
