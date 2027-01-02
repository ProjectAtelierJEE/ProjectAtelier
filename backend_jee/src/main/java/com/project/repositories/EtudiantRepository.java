package com.project.repositories;

import java.sql.CallableStatement;
import java.sql.Connection;
// import java.sql.SQLException;

import com.project.repositories.enums.Role;

import jakarta.enterprise.context.ApplicationScoped;
import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;
import jakarta.inject.Inject;
import java.sql.Types;
/**
 * EtudiantRepository
 */
@ApplicationScoped
public class EtudiantRepository {

  @PersistenceContext(unitName = "fablab_etudiant")
  private EntityManager em;
 
  @Inject 
  private DbConnection db;



public String inscrire_etudiant(Long id_etudiant, Long id_groupe) {
  try (Connection conn = db.connection(Role.ETUDIANT)) {
    try (CallableStatement cs = conn.prepareCall(
        "{call PROJECTATELIERDB.inscrire_etudiant(?,?,?)}")) {
      cs.setLong(1, id_etudiant);
      cs.setLong(2, id_groupe);
      cs.registerOutParameter(3, Types.VARCHAR);
      cs.execute();
      return cs.getString(3);
    }

  } catch (Exception e) {
    e.printStackTrace();
    return "Erreur lors de l'inscription de l'étudiant.";
  }
}
}
