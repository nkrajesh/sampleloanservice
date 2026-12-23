ALTER TABLE cardapplication
    ADD COLUMN client_id VARCHAR(100) NOT NULL ,
    ADD COLUMN application_data JSONB NOT NULL ,
    ADD CONSTRAINT fk_clientid
        FOREIGN KEY (client_id) REFERENCES client_mappings (client_id);