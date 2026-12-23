package com.vanigaranaya.loanservice.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.nimbusds.jose.*;
import com.nimbusds.jose.crypto.RSADecrypter;
import com.nimbusds.jose.crypto.RSAEncrypter;
import com.nimbusds.jose.jwk.RSAKey;
import com.nimbusds.jose.jwk.gen.RSAKeyGenerator;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class CryptoService {
    private static final Logger logger = LoggerFactory.getLogger(CryptoService.class);

    private final RSAKey rsaKey;
    private final ObjectMapper  objectMapper;

    public CryptoService(ObjectMapper objectMapper) throws Exception {
        this.rsaKey = new RSAKeyGenerator(2048).keyID("prospect-key-id").generate();
        this.objectMapper = objectMapper;
    }

    public String encrypt(Object obj) throws Exception {
        JWEHeader jweHeader = new JWEHeader.Builder(JWEAlgorithm.RSA_OAEP_256, EncryptionMethod.A128GCM).
                keyID("prospect-key-id").build();
        String jsonStr = objectMapper.writeValueAsString(obj);
        logger.debug("Encrypting payload of {} characters", jsonStr.length());
        Payload payload = new Payload(jsonStr);
        JWEObject jweObject = new JWEObject(jweHeader, payload);
        jweObject.encrypt(new RSAEncrypter(rsaKey.toRSAPublicKey()));
        return  jweObject.serialize();
    }

    public <T> T decrypt(String jweString, Class<T> valueType) throws Exception {
        JWEObject jweObject = JWEObject.parse(jweString);
        jweObject.decrypt(new RSADecrypter(rsaKey.toRSAPrivateKey()));
        return objectMapper.readValue(jweObject.getPayload().toString(), valueType);
    }


}
