package com.enterprise.inventory.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.ArrayList;

@RestController
@RequestMapping("/api/v1/inventory")
public class InventoryController {

    // Mock endpoint for standard CRUD operations
    @GetMapping("/items")
    public ResponseEntity<List<String>> getAllInventoryItems() {
        // In a real application, this would fetch from PostgreSQL
        List<String> mockItems = new ArrayList<>();
        mockItems.add("INV-101: Industrial Router");
        mockItems.add("INV-102: Fragile Glass Sensors");
        return ResponseEntity.ok(mockItems);
    }

    // Mock endpoint demonstrating the AI/RAG integration entry point
    @PostMapping("/rag-query")
    public ResponseEntity<String> processNaturalLanguageQuery(@RequestBody String userQuery) {
        // Here, the backend would typically pass the query to LangChain/Python service
        // or process it via Spring AI to convert natural language to SQL/Vector Search.
        
        System.out.println("Received RAG Query: " + userQuery);
        String mockAiResponse = "Processed query against Vector DB and relational database.";
        
        return ResponseEntity.ok(mockAiResponse);
    }
}
