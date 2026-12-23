ALTER TABLE cardapplication
    ADD COLUMN app_submission_date DATE NOT NULL DEFAULT CURRENT_DATE;
ALTER TABLE cardapplication
    ADD COLUMN app_submission_channel INTEGER NOT NULL;
ALTER TABLE cardapplication
    ADD CONSTRAINT fk_app_submission_channel
        FOREIGN KEY (app_submission_channel) REFERENCES lookup_value (lookup_value_id);