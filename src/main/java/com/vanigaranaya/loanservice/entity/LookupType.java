package com.vanigaranaya.loanservice.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import lombok.Getter;
import lombok.Setter;
import org.hibernate.annotations.ColumnDefault;

import java.time.Instant;

@Getter
@Setter
@Entity
@Table(name = "lookup_type")
public class LookupType {
    @Id
    @Column(name = "lookup_id", nullable = false)
    private Integer id;

    @Size(max = 15)
    @NotNull
    @Column(name = "lookup_type", nullable = false, length = 15)
    private String lookupType;

    @Size(max = 255)
    @NotNull
    @Column(name = "lookup_desc", nullable = false)
    private String lookupDesc;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "created_ts", nullable = false)
    private Instant createdTs;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "updated_ts", nullable = false)
    private Instant updatedTs;

}