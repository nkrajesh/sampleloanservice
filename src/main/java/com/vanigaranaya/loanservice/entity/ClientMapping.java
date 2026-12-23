package com.vanigaranaya.loanservice.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import lombok.Getter;
import lombok.Setter;
import org.hibernate.annotations.ColumnDefault;

import java.time.Instant;
import java.util.LinkedHashSet;
import java.util.Set;

@Getter
@Setter
@Entity
@Table(name = "client_mappings")
public class ClientMapping {
    @Id
    @Size(max = 100)
    @Column(name = "client_id", nullable = false, length = 100)
    private String clientId;

    @Size(max = 100)
    @NotNull
    @Column(name = "client_name", nullable = false, length = 100)
    private String clientName;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "created_ts", nullable = false)
    private Instant createdTs;

    @NotNull
    @ColumnDefault("CURRENT_TIMESTAMP")
    @Column(name = "updated_ts", nullable = false)
    private Instant updatedTs;

    @OneToMany(mappedBy = "client")
    private Set<Cardapplication> cardapplications = new LinkedHashSet<>();

}