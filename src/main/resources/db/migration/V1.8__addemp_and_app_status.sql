ALTER TABLE cardapplication
    ADD COLUMN app_status_id INTEGER NOT NULL;
ALTER TABLE cardapplication
    ADD CONSTRAINT fk_app_status
        FOREIGN KEY (app_status_id) REFERENCES lookup_value (lookup_value_id);
ALTER TABLE cardapplication
    ADD COLUMN emp_status_id INTEGER NOT NULL;
ALTER TABLE cardapplication
    ADD CONSTRAINT fk_emp_status
        FOREIGN KEY (emp_status_id) REFERENCES lookup_value (lookup_value_id);