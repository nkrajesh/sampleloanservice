package com.vanigaranaya.loanservice.entity;

import com.fasterxml.jackson.annotation.JsonIgnore;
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
@Table(name = "lookup_value")
public class LookupValue {
    @JsonIgnore
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "lookup_value_id", nullable = false)
    private Integer id;

    @JsonIgnore
    @NotNull
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "lookup_type_id", nullable = false)
    private LookupType lookupType;

    @Size(max = 25)
    @NotNull
    @Column(name = "lookup_value", nullable = false, length = 25)
    private String lookupValue;

    @Size(max = 255)
    @NotNull
    @Column(name = "lookup_desc", nullable = false)
    private String lookupDesc;

    @JsonIgnore
    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "created_ts", nullable = false)
    private Instant createdTs;

    @JsonIgnore
    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "updated_ts", nullable = false)
    private Instant updatedTs;

}