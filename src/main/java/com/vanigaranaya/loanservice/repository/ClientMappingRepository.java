package com.vanigaranaya.loanservice.repository;

import com.vanigaranaya.loanservice.entity.ClientMapping;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ClientMappingRepository extends JpaRepository<ClientMapping,String> {
}
