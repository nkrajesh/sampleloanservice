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
@Table(name = "application_phones")
public class ApplicationPhone {
    @Id
    @ColumnDefault("nextval('application_phones_app_phone_id_seq')")
    @Column(name = "app_phone_id", nullable = false)
    private Integer id;

    @NotNull
    @Column(name = "phone_type", nullable = false)
    private Integer phoneType;

    @Size(max = 15)
    @NotNull
    @Column(name = "phone_number", nullable = false, length = 15)
    private String phoneNumber;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "created_ts", nullable = false)
    private Instant createdTs;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "updated_ts", nullable = false)
    private Instant updatedTs;

    @ColumnDefault("true")
    @Column(name = "enabled")
    private Boolean enabled;

    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "applicationid", nullable = false)
    private Cardapplication applicationid;

}