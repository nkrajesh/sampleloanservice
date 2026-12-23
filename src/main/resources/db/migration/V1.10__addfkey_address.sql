ALTER TABLE application_address
    ADD CONSTRAINT fk_address_type
        FOREIGN KEY (address_type) REFERENCES lookup_value (lookup_value_id);