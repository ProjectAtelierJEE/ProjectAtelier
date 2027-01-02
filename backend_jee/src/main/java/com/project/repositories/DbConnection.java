package com.project.repositories;

import java.sql.Connection;

import javax.sql.DataSource;

import jakarta.annotation.Resource;
import jakarta.enterprise.context.ApplicationScoped;

import com.project.repositories.enums.Role;
/**
 * DbConnection
 */

@ApplicationScoped
public class DbConnection {

  @Resource(lookup = "jdbc/fablabEtudiant")
  private DataSource etudiantDs;

  @Resource(lookup = "jdbc/fablabResponsable")
  private DataSource responsableDs;

  public Connection connection(Role role) throws Exception {
    
    DataSource ds = role == Role.ETUDIANT ? etudiantDs : responsableDs;

    try {
      return ds.getConnection(); 
    } catch (Exception e) {
      throw new Exception("Failed to get connection from DataSource", e);
    }
  }
  
}
