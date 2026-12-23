package com.vanigaranaya.loanservice.entity;

import com.vanigaranaya.loanservice.dto.ApplicationRequest;
import jakarta.persistence.*;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import lombok.Getter;
import lombok.Setter;
import org.hibernate.annotations.ColumnDefault;
import org.hibernate.annotations.JdbcTypeCode;
import org.hibernate.type.SqlTypes;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.OffsetDateTime;
import java.util.LinkedHashSet;
import java.util.Map;
import java.util.Set;

@Getter
@Setter
@Entity
@Table(name = "cardapplication")
public class Cardapplication {
    @Id
    @Size(max = 16)
    @Column(nullable = false, length = 16, name = "applicationid")
    private String applicationid;

    @Size(max = 25)
    @NotNull
    @Column(nullable = false, length = 25, name = "\"firstName\"")
    private String firstName;

    @Size(max = 30)
    @NotNull
    @Column(nullable = false, length = 30, name = "\"lastName\"")
    private String lastName;

    @Size(max = 30)
    @Column(length = 30, name = "\"middleName\"")
    private String middleName;

    @Size(max = 15)
    @NotNull
    @Column(nullable = false, length = 15, name = "\"govId\"")
    private String govId;

    @NotNull
    @Column(nullable = false, name = "\"date_of_birth\"")
    private LocalDate dateOfBirth;

    @NotNull
    @Column(name = "salary", nullable = false, precision = 15, scale = 2)
    private BigDecimal salary;

    @Size(max = 50)
    @NotNull
    @Column(name = "email", nullable = false, length = 50)
    private String email;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "created_ts", nullable = false)
    private LocalDateTime createdTs;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "updated_ts", nullable = false)
    private LocalDateTime updatedTs;

    @Size(max = 20)
    @NotNull
    @Column(name = "card_type", nullable = false, length = 20)
    private String cardType;

    @Size(max = 255)
    @NotNull
    @Column(name = "\"govId_enc\"", nullable = false)
    private String govidEnc;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "gov_id_type", nullable = false)
    private LookupValue govIdType;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "education_level_id", nullable = false)
    private LookupValue educationLevel;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "app_status_id", nullable = false)
    private LookupValue appStatus;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "emp_status_id", nullable = false)
    private LookupValue empStatus;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "app_submission_channel", nullable = false)
    private LookupValue appSubmissionChannel;

    @ColumnDefault("CURRENT_DATE")
    @Column(name = "app_submission_date")
    private LocalDate appSubmissionDate;

    @OneToMany(mappedBy = "applicationid")
    private Set<ApplicationAddress> applicationAddresses = new LinkedHashSet<>();

    @OneToMany(mappedBy = "applicationid")
    private Set<ApplicationPhone> applicationPhones = new LinkedHashSet<>();

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "client_id", nullable = false)
    private ClientMapping client;

    @NotNull
    @Column(name = "application_data", nullable = false, columnDefinition = "jsonb")
    @JdbcTypeCode(SqlTypes.JSON)
    private ApplicationRequest applicationData;

    @Size(max = 100)
    @Column(name = "prospect_user_id", length = 100)
    private String prospectUserId;

}