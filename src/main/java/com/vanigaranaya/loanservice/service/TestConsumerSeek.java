package com.vanigaranaya.loanservice.service;

import com.vanigaranaya.loanservice.dto.ApplicationRequest;
import org.apache.kafka.common.TopicPartition;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.context.annotation.Profile;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.kafka.listener.ConsumerSeekAware;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.security.SecureRandom;
import java.util.Collection;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

@Service
@Profile("disabled")
public class TestConsumerSeek implements ConsumerSeekAware {
    private static final Logger logger = LoggerFactory.getLogger(TestConsumerSeek.class);

    private final ThreadLocal<ConsumerSeekCallback> callbackForThread = new ThreadLocal<>();

    private final Map<TopicPartition, ConsumerSeekCallback> callbacks = new ConcurrentHashMap<>();
    private final SecureRandom random = new SecureRandom();

    @Override
    public void registerSeekCallback(ConsumerSeekCallback callback) {
        System.out.println("registerSeekCallback for groupId..., "+ callback.getGroupId());
        this.callbackForThread.set(callback);
    }

    @Override
    public void onPartitionsAssigned(Map<TopicPartition, Long> assignments, ConsumerSeekCallback callback) {
        System.out.println("onPartitionsAssigned for groupId..., "+ callback.getGroupId());
        assignments.forEach((topicPartition, consumerSeekCallback) -> {
            System.out.println(topicPartition.partition() +"..." +topicPartition.topic() +"offset.. " + consumerSeekCallback);
        });
        assignments.keySet().forEach(
                tp -> this.callbacks.put(tp, this.callbackForThread.get()));
    }

    @Override
    public void onPartitionsRevoked(Collection<TopicPartition> partitions) {
        partitions.forEach(tp -> this.callbacks.remove(tp));
        this.callbackForThread.remove();
    }

    @Override
    public void onIdleContainer(Map<TopicPartition, Long> assignments, ConsumerSeekCallback callback) {
    }

    public void seekToStart() {
        System.out.println("seekToStart");
        this.callbacks.forEach(
                (tp, callback) -> {
                    System.out.println("inside cor each");
                    callback.seekToBeginning(tp.topic(), tp.partition());
                });
    }

    @Transactional
    @KafkaListener(groupId = "loantopic-consumer", topics = "loantopic")
    public void saveApplicationFromKafka(ApplicationRequest request) throws Exception{
        if (!random.nextBoolean())
        {
            throw new RuntimeException("randomException");
        } else {
            System.out.println("in saving applicaition ot kafka .. " + request.getAnnualIncome());
        }
    }
}
