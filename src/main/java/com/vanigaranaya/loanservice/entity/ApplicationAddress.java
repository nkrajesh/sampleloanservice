package com.vanigaranaya.loanservice.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import lombok.Getter;
import lombok.Setter;
import org.hibernate.annotations.ColumnDefault;

import java.time.Instant;

@Getter
@Setter
@Entity
@Table(name = "application_address")
public class ApplicationAddress {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "address_id", nullable = false)
    private Integer id;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "address_type", nullable = false)
    private LookupValue addressType;

    @Size(max = 30)
    @NotNull
    @Column(name = "address_1", nullable = false, length = 30)
    private String address1;

    @Size(max = 50)
    @Column(name = "address_2", length = 50)
    private String address2;

    @Size(max = 50)
    @NotNull
    @Column(name = "city", nullable = false, length = 50)
    private String city;

    @Column(name = "state")
    private Integer state;

    @Size(max = 9)
    @NotNull
    @Column(name = "zip", nullable = false, length = 9)
    private String zip;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "applicationid", nullable = false)
    private Cardapplication applicationid;

    @NotNull
    @ColumnDefault("true")
    @Column(name = "enabled", nullable = false)
    private Boolean enabled = false;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "created_ts", nullable = false)
    private Instant createdTs;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "updaed_ts", nullable = false)
    private Instant updaedTs;

}