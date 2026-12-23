package com.vanigaranaya.loanservice.repository;

import com.vanigaranaya.loanservice.entity.LookupValue;
import org.springframework.data.repository.CrudRepository;

import java.util.List;

public interface LookupValueRepository extends CrudRepository<LookupValue, Integer>{

    List<LookupValue> findLookupValueByLookupValue(String lookupValue);
    List<LookupValue> findLookupValueByLookupTypeLookupType(String lookupValue);

 /*   select b.lookup_type, a.lookup_value,a.lookup_desc from lookup_value a,
    lookup_type b where a.lookup_type_id= b.lookup_id order by lookup_type;*/
}
