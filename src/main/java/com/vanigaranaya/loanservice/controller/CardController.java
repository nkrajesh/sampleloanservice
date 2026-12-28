package com.vanigaranaya.loanservice.controller;

import com.vanigaranaya.loanservice.dto.ApplicationRequest;
import com.vanigaranaya.loanservice.service.CardApplicationService;
import jakarta.validation.Valid;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.Authentication;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class CardController {

    private static final Logger logger = LoggerFactory.getLogger(CardController.class);

    private final CardApplicationService cardApplicationService;
    //private final TestConsumerSeek testConsumerSeek;

    public CardController(CardApplicationService cardApplicationService
                          ) {
        this.cardApplicationService = cardApplicationService;
        //this.testConsumerSeek = testConsumerSeek;
    }

    @GetMapping("/hello")
    public String hello() {
        return "Hello!";
    }

    @GetMapping("/testSeek")
    public String testSeek() {
       // testConsumerSeek.seekToStart();
        return "Test Consumer Seek!";
    }

    @PostMapping("/apply")
    public ResponseEntity<String> apply(@RequestBody @Valid ApplicationRequest request, Authentication authentication) {
        String clientId = null;
        if (authentication != null && authentication.getPrincipal() instanceof Jwt jwt) {
            clientId = jwt.getClaimAsString("client_id");
        } else {
            logger.warn("Authentication principal is not of type Jwt or is null");
            clientId = "12345678901234"; // Fallback client ID
        }
        try {
            cardApplicationService.saveApplication(request, clientId);
        } catch (Exception e) {
            logger.error("Failed to submit application for clientId={}", clientId, e);
            throw new RuntimeException(e);
        }
        return new ResponseEntity<>(
                "Application Accepted. You will receiving Email confirming the Acceptance.",
                HttpStatus.CREATED);
    }
}
