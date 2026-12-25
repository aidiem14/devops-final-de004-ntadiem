package com.ptit.devops.lab;

import java.util.List;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Repository;

@Repository
public class LabRepository {
    private final JdbcTemplate jdbc;

    public LabRepository(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    public List<LabItem> findAll() {
        return jdbc.query(
            "SELECT id, name, location, status FROM equipment ORDER BY id",
            (rs, rowNum) -> new LabItem(
                rs.getLong("id"), rs.getString("name"),
                rs.getString("location"), rs.getString("status")
            )
        );
    }
}
