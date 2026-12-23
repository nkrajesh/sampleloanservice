package com.vanigaranaya.loanservice.dto;

import com.fasterxml.jackson.annotation.JsonFormat;
import com.vanigaranaya.loanservice.model.EducationType;
import com.vanigaranaya.loanservice.model.EmpStatus;
import com.vanigaranaya.loanservice.model.GovIdType;
import jakarta.validation.Valid; // For nested validation
import jakarta.validation.constraints.*;
import lombok.Data;
import lombok.NoArgsConstructor;
import lombok.AllArgsConstructor;

import java.math.BigDecimal;
import java.time.LocalDate;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ApplicationRequest {
    @NotBlank(message = "First name is required and cannot exceed 25 characters")
    @Size(min = 2, max = 25)
    private String firstName;

    @NotBlank(message = "Last name is required and cannot exceed 30 characters")
    @Size(min = 2, max = 30)
    private String lastName;

    @Size(max = 30, message = "Middle name cannot exceed 30 characters")
    private String middleName;


    @NotNull(message = "Date of birth is required")
    @Past(message = "Date of birth must be in the past")
    //@JsonFormat(pattern = "yyyy-MM-dd")
    private LocalDate dateOfBirth;

    @NotNull(message = "Physical Address is required")
    @Valid
    private AddressRequest physicalAddress;

    private boolean isMailingSameAsPhysical;

    @NotBlank(message = "Email is required")
    @Email(message = "Invalid email format")
    private String email;

    @NotBlank(message = "SSN/ITIN is required")
    //@Pattern(regexp = "^(?!000|666)[0-8][0-9]{2}-(?!00)[0-9]{2}-(?!0000)[0-9]{4}$|^(?!000|666)[0-8][0-9]{2}(?!00)[0-9]{2}(?!0000)[0-9]{4}$", message = "Invalid SSN/ITIN format")
    private String ssnOrItin;

    @NotNull(message = "Annual income is required")
    @DecimalMin(value = "0.0", inclusive = false, message = "Annual income must be equla or greater than 0 and not greater than 500000.")
    @DecimalMax(value = "500000", inclusive = true , message = "Annual income must be equla or greater than 0 and not greater than 500000." )
    private BigDecimal annualIncome;

    @NotNull(message = "Education is required")
    private EducationType education;

    @NotNull(message = "Employment status is required")
    private EmpStatus employmentStatus;

}