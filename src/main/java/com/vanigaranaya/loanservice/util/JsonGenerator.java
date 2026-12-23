package com.vanigaranaya.loanservice.util;


import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import com.vanigaranaya.loanservice.dto.AddressRequest;
import com.vanigaranaya.loanservice.dto.ApplicationRequest;
import com.vanigaranaya.loanservice.model.AddressType;
import com.vanigaranaya.loanservice.model.EducationType;
import com.vanigaranaya.loanservice.model.EmpStatus;
import com.vanigaranaya.loanservice.model.USStates;

import java.math.BigDecimal;
import java.sql.Date;
import java.text.DateFormat;
import java.text.SimpleDateFormat;
import java.time.LocalDate;
import java.time.Month;

public class JsonGenerator {
    public static void main(String[] args) throws Exception {
        ApplicationRequest req = new ApplicationRequest();
        req.setFirstName("Raj");
        req.setLastName("nat");
        req.setEmail("nkrajesh@hotmail.com");
        req.setSsnOrItin("736990303");
        req.setDateOfBirth(LocalDate.of(1974, Month.JULY,1));
        req.setAnnualIncome(BigDecimal.valueOf(100000.00));
        req.setEducation(EducationType.MASTERS);
        req.setEmploymentStatus(EmpStatus.FULLTIME);
        AddressRequest addr = new AddressRequest();
        addr.setAddressType(AddressType.PHYSICAL);
        addr.setAddressLine1("5530 Winston Ct.");
        addr.setState(USStates.GA);
        addr.setCity("Cumming");
        addr.setZipCode("30040");
        req.setPhysicalAddress(addr);
        req.setMailingSameAsPhysical(true);
        ObjectMapper mapper = new ObjectMapper();
        mapper.registerModule(new JavaTimeModule());
        mapper.disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);
        System.out.println(mapper.writerWithDefaultPrettyPrinter().writeValueAsString(req));
    }
}