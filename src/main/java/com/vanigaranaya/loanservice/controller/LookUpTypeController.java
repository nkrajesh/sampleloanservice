package com.vanigaranaya.loanservice.controller;

import com.vanigaranaya.loanservice.entity.LookupValue;
import com.vanigaranaya.loanservice.service.LookupService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class LookUpTypeController {

    private final LookupService lookupService;

    public LookUpTypeController(LookupService lookupService) {
        this.lookupService = lookupService;
    }

    @GetMapping("/lookupValues/{lookupType}")
    public List<LookupValue> retrieveLookupValues(@PathVariable String lookupType) {
        return lookupService.findByLookuptype(lookupType);
    }

    @GetMapping("/lookupValue/{lookupValue}")
    public List<LookupValue> retrieveLookupValue(@PathVariable String lookupValue) {
        return lookupService.findByLookupValue(lookupValue);
    }

    @GetMapping("/lookupValues")
    public Map<String, List<LookupValue>> retrieveAllLookupValues() {

        return lookupService.findAllLookuptypes();
    }
}
