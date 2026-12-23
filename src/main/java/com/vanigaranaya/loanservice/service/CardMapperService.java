package com.vanigaranaya.loanservice.service;

import com.vanigaranaya.loanservice.dto.ApplicationRequest;
import com.vanigaranaya.loanservice.entity.Cardapplication;
import com.vanigaranaya.loanservice.model.AppStatus;
import com.vanigaranaya.loanservice.model.CardType;
import com.vanigaranaya.loanservice.model.GovIdType;
import com.vanigaranaya.loanservice.model.SubmissionChannel;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Component;

import java.time.Clock;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoField;

@Component
public class CardMapperService {

    private final LookupService lookupService;
    private final ClientMappingService clientMappingService;
    private final Clock clock;

    public CardMapperService(LookupService lookupService, ClientMappingService clientMappingService, Clock clock) {
        this.lookupService = lookupService;
        this.clientMappingService = clientMappingService;
        this.clock = clock;
    }

    public Cardapplication generateCardapplication(ApplicationRequest applicationRequest, String clientId) {
        Cardapplication cardapplication = new Cardapplication();
        cardapplication.setApplicationid(generateAppId());
        cardapplication.setCardType(CardType.CREDIT.getCardTypeId());
        cardapplication.setFirstName(applicationRequest.getFirstName());
        cardapplication.setLastName(applicationRequest.getLastName());
        cardapplication.setEmail(applicationRequest.getEmail());
        cardapplication.setDateOfBirth(applicationRequest.getDateOfBirth());
        cardapplication.setSalary(applicationRequest.getAnnualIncome());
        cardapplication.setGovId(applicationRequest.getSsnOrItin());
        cardapplication.setGovIdType(lookupService.findByLookupValue(GovIdType.SSN.name()).getFirst());
        cardapplication.setGovidEnc(applicationRequest.getSsnOrItin());
        cardapplication.setEducationLevel(lookupService.findByLookupValue(applicationRequest.getEducation().name()).getFirst());
        cardapplication.setEmpStatus(lookupService.findByLookupValue(applicationRequest.getEmploymentStatus().name()).getFirst());
        cardapplication.setAppStatus(lookupService.findByLookupValue(AppStatus.SUBMITTED.name()).getFirst());
        cardapplication.setCreatedTs(LocalDateTime.now());
        cardapplication.setUpdatedTs(LocalDateTime.now());
        cardapplication.setAppSubmissionDate(LocalDate.now());
        cardapplication.setAppSubmissionChannel(lookupService.findByLookupValue(SubmissionChannel.AFFILIATE.name()).getFirst());
        cardapplication.setApplicationData(applicationRequest);
        cardapplication.setClient(clientMappingService.getClientMappingByClientId(clientId));
        return cardapplication;
    }

    private String generateAppId(){
        LocalDateTime now = LocalDateTime.now(clock);
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yy");
        /*
        System.out.println("now getdayofyear "+ getPaddedValue(now.getDayOfYear(), 3));
        System.out.println("now hour "+ getPaddedValue(now.getHour(),3));
        System.out.println("now minute "+ getPaddedValue(now.getMinute(), 2));
        System.out.println("now second "+ getPaddedValue(now.getSecond(), 2));
        System.out.println("now millisecond "+ getPaddedValue(now.get(ChronoField.MILLI_OF_SECOND), 3));
        System.out.println("cardType .." + CardType.CREDIT.getCardTypeId());
        */
        return new StringBuffer()
                .append(formatter.format(now))
                .append(getPaddedValue(now.getDayOfYear(), 3))
                .append(getPaddedValue(now.getHour(), 2))
                .append(getPaddedValue(now.getMinute(), 2))
                .append(getPaddedValue(now.getSecond(), 2))
                .append(getPaddedValue(now.get(ChronoField.MILLI_OF_SECOND), 3))
                .append(CardType.CREDIT.getCardTypeId())
                .toString();
    }

    private String getPaddedValue(int val, int size){
        return  StringUtils.leftPad(String.valueOf(val), size,"0");
    }

}