package com.vanigaranaya.loanservice.service;

import com.vanigaranaya.loanservice.entity.ClientMapping;
import com.vanigaranaya.loanservice.exception.ClientNotFoundException;
import com.vanigaranaya.loanservice.repository.ClientMappingRepository;
import org.springframework.stereotype.Service;

@Service
public class ClientMappingService {

    private final ClientMappingRepository clientMappingRepository;

    public ClientMappingService(ClientMappingRepository clientMappingRepository) {
        this.clientMappingRepository = clientMappingRepository;
    }

    public String getClientNameByClientId(String clientId) {
        return clientMappingRepository.findById(clientId).map(ClientMapping::getClientName).orElseThrow(() -> new ClientNotFoundException(clientId));
    }

    public ClientMapping getClientMappingByClientId(String clientId) {
        return clientMappingRepository.findById(clientId).orElseThrow(() -> new ClientNotFoundException(clientId));
    }

}
