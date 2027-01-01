package com.project.entities;

// Ligne exacte de la table ETUDIANTS dans Oracle (avec getters et setters).
public class Etudiant {
    private Long id_etudiant;
    private String nom;
    private String prenom;
    private String email;
    private String filiere;
    private String password_hash;

    public Etudiant() {}

    public Etudiant(Long id_etudiant, String nom, String prenom, String email, String filiere, String password_hash) {
        this.id_etudiant = id_etudiant;
        this.nom = nom;
        this.prenom = prenom;
        this.email = email;
        this.filiere = filiere;
        this.password_hash = password_hash;
    }

    public Long getId_etudiant() { return id_etudiant; }
    public void setId_etudiant(Long id_etudiant) { this.id_etudiant = id_etudiant; }

    public String getNom() { return nom; }
    public void setNom(String nom) { this.nom = nom; }

    public String getPrenom() { return prenom; }
    public void setPrenom(String prenom) { this.prenom = prenom; }

    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }

    public String getFiliere() { return filiere; }
    public void setFiliere(String filiere) { this.filiere = filiere; }

    public String getPassword_hash() { return password_hash; }
    public void setPassword_hash(String password_hash) { this.password_hash = password_hash; }
}
