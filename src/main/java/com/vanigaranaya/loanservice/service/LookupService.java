package com.vanigaranaya.loanservice.service;

import com.vanigaranaya.loanservice.entity.LookupType;
import com.vanigaranaya.loanservice.entity.LookupValue;
import com.vanigaranaya.loanservice.exception.NotValidValueException;
import com.vanigaranaya.loanservice.exception.ResourceNotFoundException;
import com.vanigaranaya.loanservice.repository.LookupTypeRepository;
import com.vanigaranaya.loanservice.repository.LookupValueRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;
import java.util.stream.StreamSupport;

@Service
public class LookupService {

    private final LookupValueRepository lookupValueRepository;
    private final LookupTypeRepository lookupTypeRepository;
    public LookupService(LookupValueRepository lookupValueRepository,  LookupTypeRepository lookupTypeRepository) {
        this.lookupValueRepository = lookupValueRepository;
        this.lookupTypeRepository = lookupTypeRepository;
    }

    public List<LookupValue> findByLookupValue(String lookUpvalue) {
        if (lookUpvalue == null || lookUpvalue.trim().isEmpty()) {
            throw new NotValidValueException("Lookup value must not be null or empty");
        }

        List<LookupValue> lookupValues = lookupValueRepository.findLookupValueByLookupValue(lookUpvalue);
        if (lookupValues == null || lookupValues.isEmpty()) {
            throw new ResourceNotFoundException("No lookup values found for " + lookUpvalue);
        }
        return lookupValues;
    }

    public List<LookupValue> findByLookuptype(String lookUptype) {
        if (lookUptype == null || lookUptype.trim().isEmpty()) {
            throw new NotValidValueException("Lookup type must not be null or empty");
        }

        List<LookupValue> lookupValues = lookupValueRepository.findLookupValueByLookupTypeLookupType(lookUptype);
        if (lookupValues == null || lookupValues.isEmpty()) {
            throw new ResourceNotFoundException("No lookup values found for lookup type: " + lookUptype);
        }
        return lookupValues;
    }

    public Map<String, List<LookupValue>> findAllLookuptypes() {

        // Fetch all LookupTypes to map their ids to names (e.g., "STATES", "EDUCATIONLEVEL")
        Map<Integer, String> lookupTypeNamesById = StreamSupport.stream(lookupTypeRepository.findAll().spliterator(), false)
                .collect(Collectors.toMap(LookupType::getId, LookupType::getLookupType));

        // Group every lookup value under its owning type's name, skipping any orphaned values
        return StreamSupport.stream(lookupValueRepository.findAll().spliterator(), false)
                .filter(value -> value.getLookupType() != null
                        && lookupTypeNamesById.containsKey(value.getLookupType().getId()))
                .collect(Collectors.groupingBy(
                        value -> lookupTypeNamesById.get(value.getLookupType().getId()),
                        Collectors.toList()));
    }


}
