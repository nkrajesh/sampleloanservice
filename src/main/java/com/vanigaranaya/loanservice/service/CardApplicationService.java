package com.vanigaranaya.loanservice.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.vanigaranaya.loanservice.dto.ApplicationRequest;
import com.vanigaranaya.loanservice.repository.CardApplicationRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.ImmediateAcknowledgeAmqpException;
import org.springframework.cloud.stream.function.StreamBridge;
import org.springframework.context.annotation.Bean;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.messaging.Message;
import org.springframework.messaging.support.MessageBuilder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.function.Consumer;

@Service
public class CardApplicationService {

    private static final Logger logger = LoggerFactory.getLogger(CardApplicationService.class);

    private final CardApplicationRepository cardApplicationRepository;
    //private final KafkaTemplate<String, Object> kafkaTemplate;
    private final ObjectMapper objectMapper;
    private final StreamBridge streamBridge;
    private final CryptoService cryptoService;
    private final KafkaTemplate kafkaTemplate;
    private final CardMapperService cardMapperService;

    public CardApplicationService(CardApplicationRepository cardApplicationRepository,
                                  //KafkaTemplate<String, Object> kafkaTemplate,
                                  ObjectMapper objectMapper,
                                  StreamBridge streamBridge,
                                  CryptoService cryptoService,
                                  KafkaTemplate kafkaTemplate,
                                  CardMapperService cardMapperService) {
        this.cardApplicationRepository = cardApplicationRepository;
        this.objectMapper = objectMapper;
        this.streamBridge = streamBridge;
        this.cryptoService =  cryptoService;
        this.kafkaTemplate = kafkaTemplate;
        this.cardMapperService = cardMapperService;
    }

    @Transactional
    public void saveApplication(ApplicationRequest request, String clientId) throws Exception {
        //String jweString = cryptoService.encrypt(request);
        //System.out.println("jweString:"+jweString);
        //Message<String> message = MessageBuilder.withPayload(jweString).setHeader("x-client-id",clientId).build();
        Message<ApplicationRequest> message = MessageBuilder.withPayload(request).
                setHeader("x-client-id",clientId)
                .build();
        CompletableFuture<SendResult<String, ApplicationRequest>> sendResult = kafkaTemplate.send("loantopic", request);
        sendResult.whenComplete((result, ex) -> {
            if (ex != null) {
                logger.error("Error while submitting record to topic loantopic for clientId={}", clientId, ex);
            } else {
                logger.info("Record successfully submitted to topic {} with key {}",
                        result.getRecordMetadata().topic(), result.getProducerRecord().key());
            }
        });
        //streamBridge.send("prospect-out-0", message);
    }

    private void saveProspect(ApplicationRequest request, String clientId) {
        try {
            cardApplicationRepository.save(cardMapperService.generateCardapplication(request,clientId));
        } catch (Exception e) {
            throw new RuntimeException(e.getMessage());
        }
    }


    @Bean
    public Consumer<Message<String>> prospect() {
        /*    return message -> {
            System.out.println("prorcessing messages.................");
        };*/
        return app -> {
            @SuppressWarnings("unchecked")
            List<Map<String, Object>> xDeath = (List<Map<String, Object>>) app.getHeaders().get("x-death");
            if (xDeath != null && !xDeath.isEmpty()) {
                Map<String, Object> mostRecent = xDeath.get(0);
                if (mostRecent.get("count").equals(3L)) {
                    throw new ImmediateAcknowledgeAmqpException("failed after 3 attempts");
                }
                logger.info("Retry attempt {} for message, x-death details: {}", mostRecent.get("count"), mostRecent);
            }
            ApplicationRequest appreq;
            try {
                appreq = cryptoService.decrypt(app.getPayload(), ApplicationRequest.class);
                logger.debug("Successfully decrypted prospect message");
            } catch (Exception e) {
                throw new RuntimeException(e);
            }
            saveProspect(appreq, (String) app.getHeaders().get("x-client-id"));
        };
    }

}