package com.vanigaranaya.loanservice.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.time.Clock;

@Configuration
public class AppConfig {

    @Bean
    public Clock getClock() {
        return Clock.systemDefaultZone();
    }
}
