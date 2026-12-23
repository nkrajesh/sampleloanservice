ALTER TABLE cardapplication drop COLUMN EDUCATION;
ALTER TABLE cardapplication
    ADD COLUMN education_level_id INTEGER NOT NULL;
ALTER TABLE cardapplication
    ADD CONSTRAINT fk_education_level
        FOREIGN KEY (education_level_id) REFERENCES lookup_value (lookup_value_id);