ALTER TABLE application_address
    ADD CONSTRAINT fk_application_id
        FOREIGN KEY (applicationid) REFERENCES cardapplication (applicationid);