package com.project.rest;

import jakarta.ws.rs.GET;
import jakarta.ws.rs.Path;

/**
 * Health
 */
@Path("/health")
public class Health {

  @GET
  public  String health() {
    return "OK";
  }

}
