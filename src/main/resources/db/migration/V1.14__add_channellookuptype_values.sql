-- noinspection SqlNoDataSourceInspectionForFile

INSERT INTO lookup_type values (108, 'CHANNEL','CHANNEL SUBMISSION');
INSERT INTO lookup_value (lookup_type_id, lookup_value, lookup_desc)
VALUES
    (108, 'WEB', 'application through website'),
    (108, 'AFFILIATE', 'Application through affiliate via api');
