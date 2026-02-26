-- UPD v1 minimal schema

CREATE TABLE metadata (
   key VARCHAR PRIMARY KEY,
   value VARCHAR
);

CREATE TABLE datasets (
   id VARCHAR PRIMARY KEY,
   name VARCHAR,
   modality VARCHAR,
   metadata VARCHAR
);

CREATE TABLE medias (
   id VARCHAR,
   key VARCHAR,
   media_type VARCHAR,
   blob_data BLOB,
   PRIMARY KEY (id, key)
);

CREATE TABLE entries (
   id VARCHAR PRIMARY KEY,
   dataset_id VARCHAR,
   media_url VARCHAR,
   metadata VARCHAR
);

CREATE TABLE annotations (
   id VARCHAR PRIMARY KEY,
   entry_id VARCHAR,
   shape_type VARCHAR,
   shape_args VARCHAR,
   annotation VARCHAR,
   metadata   VARCHAR
);
