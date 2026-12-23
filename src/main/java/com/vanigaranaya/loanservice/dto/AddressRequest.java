package com.vanigaranaya.loanservice.dto;

import com.vanigaranaya.loanservice.model.AddressType;
import com.vanigaranaya.loanservice.model.USStates;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import lombok.Data;
import lombok.NoArgsConstructor;
import lombok.AllArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class AddressRequest {
    @NotNull(message = "Address Type(Mailing/Physical) is required")
    private AddressType addressType;
    @NotBlank(message = "Address Line 1 is required")
    private String addressLine1;
    private String addressLine2;
    @NotBlank(message = "City is required")
    private String city;
    @NotNull(message = "Valid US State is required")
    private USStates state;
    @NotBlank(message = "Zip Code is required")
    @Pattern(regexp = "^\\d{5}(-\\d{4})?$", message = "Invalid zip code format")
    private String zipCode;
}