package com.ptit.devops.lab;

import java.util.Map;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class LabController {
    private final LabRepository repository;

    @Value("${STUDENT_NAME:}")
    private String studentName;
    @Value("${STUDENT_ID:}")
    private String studentId;
    @Value("${STUDENT_CLASS:}")
    private String studentClass;
    @Value("${EXAM_CODE:004}")
    private String examCode;

    public LabController(LabRepository repository) {
        this.repository = repository;
    }

    @GetMapping({"/", "/api/equipment"})
    public Map<String, Object> list() {
        return Map.of(
            "examCode", examCode,
            "student", Map.of("name", studentName, "id", studentId, "class", studentClass),
            "items", repository.findAll()
        );
    }
}
