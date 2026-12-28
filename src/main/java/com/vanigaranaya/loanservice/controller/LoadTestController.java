package com.vanigaranaya.loanservice.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/loadtest")
public class LoadTestController {

    @GetMapping("/cpu")
    public String loadTest(@RequestParam(defaultValue = "10000", value = "duration") int durationMs) {
       System.out.println("Load test started for duration: " + durationMs + " ms");
        long startTime = System.currentTimeMillis();
        while (System.currentTimeMillis() - startTime < durationMs) {
            Math.sqrt(Math.random() * 1000); // Simulate CPU load   
        }
        System.out.println("Load test completed.");
        return "Load test completed for duration: " + durationMs + " ms";
    }
}
