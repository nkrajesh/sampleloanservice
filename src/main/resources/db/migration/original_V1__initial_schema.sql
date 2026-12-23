--
-- PostgreSQL database dump
--

-- Dumped from database version 16.6
-- Dumped by pg_dump version 16.6

-- Started on 2025-07-04 18:48:08

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 227 (class 1259 OID 16502)
-- Name: application_address; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.application_address (
                                            address_id integer NOT NULL,
                                            address_type integer NOT NULL,
                                            address_1 character varying(30) NOT NULL,
                                            address_2 character varying(50),
                                            city character varying(50) NOT NULL,
                                            state integer,
                                            zip character varying(9) NOT NULL,
                                            applicationid character varying(16) NOT NULL,
                                            enabled boolean DEFAULT true NOT NULL,
                                            created_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                            updaed_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE public.application_address OWNER TO loanservice;


--
-- TOC entry 226 (class 1259 OID 16501)
-- Name: application_address_address_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.application_address_address_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.application_address_address_id_seq OWNER TO loanservice;


--
-- TOC entry 4894 (class 0 OID 0)
-- Dependencies: 226
-- Name: application_address_address_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.application_address_address_id_seq OWNED BY public.application_address.address_id;


--
-- TOC entry 225 (class 1259 OID 16485)
-- Name: application_phones; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.application_phones (
                                           app_phone_id integer NOT NULL,
                                           phone_type integer NOT NULL,
                                           phone_number character varying(15) NOT NULL,
                                           created_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                           updated_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                           enabled boolean DEFAULT true,
                                           applicationid character varying(16) NOT NULL
);


ALTER TABLE public.application_phones OWNER TO loanservice;


--
-- TOC entry 224 (class 1259 OID 16484)
-- Name: application_phones_app_phone_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.application_phones_app_phone_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.application_phones_app_phone_id_seq OWNER TO loanservice;


--
-- TOC entry 4895 (class 0 OID 0)
-- Dependencies: 224
-- Name: application_phones_app_phone_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.application_phones_app_phone_id_seq OWNED BY public.application_phones.app_phone_id;


--
-- TOC entry 220 (class 1259 OID 16425)
-- Name: cardapplication; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.cardapplication (
                                        applicationid character varying(16) NOT NULL,
                                        "firstName" character varying(25) NOT NULL,
                                        "lastName" character varying(30) NOT NULL,
                                        "middleName" character varying(30),
                                        "govId" character varying(15) NOT NULL,
                                        date_of_birth date NOT NULL,
                                        salary numeric(15,2) NOT NULL,
                                        education character varying(20)[] NOT NULL,
                                        email character varying(50) NOT NULL,
                                        created_ts timestamp(3) with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                        updated_ts timestamp(3) with time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                        card_type character varying(20) NOT NULL,
                                        "govId_enc" character varying(255) NOT NULL,
                                        gov_id_type integer NOT NULL
);


ALTER TABLE public.cardapplication OWNER TO loanservice;


--
-- TOC entry 216 (class 1259 OID 16398)
-- Name: dept_dept_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.dept_dept_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.dept_dept_id_seq OWNER TO loanservice;


--
-- TOC entry 221 (class 1259 OID 16443)
-- Name: lookup_type; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.lookup_type (
                                    lookup_id integer NOT NULL,
                                    lookup_type character varying(15) NOT NULL,
                                    lookup_desc character varying(255) NOT NULL,
                                    created_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                    updated_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE public.lookup_type OWNER TO loanservice;


--
-- TOC entry 223 (class 1259 OID 16453)
-- Name: lookup_value; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.lookup_value (
                                     lookup_value_id integer NOT NULL,
                                     lookup_type_id integer NOT NULL,
                                     lookup_value character varying(25) NOT NULL,
                                     lookup_desc character varying(255) NOT NULL,
                                     created_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
                                     updated_ts timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE public.lookup_value OWNER TO loanservice;


--
-- TOC entry 222 (class 1259 OID 16452)
-- Name: lookup_value_lookup_value_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.lookup_value_lookup_value_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.lookup_value_lookup_value_id_seq OWNER TO loanservice;


--
-- TOC entry 4896 (class 0 OID 0)
-- Dependencies: 222
-- Name: lookup_value_lookup_value_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.lookup_value_lookup_value_id_seq OWNED BY public.lookup_value.lookup_value_id;


--
-- TOC entry 4723 (class 2604 OID 16505)
-- Name: application_address address_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.application_address ALTER COLUMN address_id SET DEFAULT nextval('public.application_address_address_id_seq'::regclass);


--
-- TOC entry 4719 (class 2604 OID 16488)
-- Name: application_phones app_phone_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.application_phones ALTER COLUMN app_phone_id SET DEFAULT nextval('public.application_phones_app_phone_id_seq'::regclass);


--
-- TOC entry 4716 (class 2604 OID 16456)
-- Name: lookup_value lookup_value_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lookup_value ALTER COLUMN lookup_value_id SET DEFAULT nextval('public.lookup_value_lookup_value_id_seq'::regclass);


--
-- TOC entry 4730 (class 2606 OID 16449)
-- Name: lookup_type Lookup_type_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lookup_type
    ADD CONSTRAINT "Lookup_type_pkey" PRIMARY KEY (lookup_id);


--
-- TOC entry 4732 (class 2606 OID 16451)
-- Name: lookup_type UQ_lookup_type; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lookup_type
    ADD CONSTRAINT "UQ_lookup_type" UNIQUE (lookup_type);


--
-- TOC entry 4734 (class 2606 OID 16462)
-- Name: lookup_value UQ_lookuptypevalue; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lookup_value
    ADD CONSTRAINT "UQ_lookuptypevalue" UNIQUE (lookup_type_id, lookup_value);


--
-- TOC entry 4742 (class 2606 OID 16510)
-- Name: application_address application_address_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.application_address
    ADD CONSTRAINT application_address_pkey PRIMARY KEY (address_id);


--
-- TOC entry 4739 (class 2606 OID 16493)
-- Name: application_phones application_phones_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.application_phones
    ADD CONSTRAINT application_phones_pkey PRIMARY KEY (app_phone_id);


--
-- TOC entry 4728 (class 2606 OID 16433)
-- Name: cardapplication cardapplication_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cardapplication
    ADD CONSTRAINT cardapplication_pkey PRIMARY KEY (applicationid);


--
-- TOC entry 4737 (class 2606 OID 16460)
-- Name: lookup_value lookup_value_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lookup_value
    ADD CONSTRAINT lookup_value_pkey PRIMARY KEY (lookup_value_id);


--
-- TOC entry 4735 (class 1259 OID 16468)
-- Name: fki_fk_lookuptype; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX fki_fk_lookuptype ON public.lookup_value USING btree (lookup_type_id);


--
-- TOC entry 4740 (class 1259 OID 16500)
-- Name: uq_phonetype_phonenumber; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX uq_phonetype_phonenumber ON public.application_phones USING btree (applicationid, phone_type, phone_number) WHERE (enabled IS TRUE);


--
-- TOC entry 4745 (class 2606 OID 16494)
-- Name: application_phones fk_applicationid; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.application_phones
    ADD CONSTRAINT fk_applicationid FOREIGN KEY (applicationid) REFERENCES public.cardapplication(applicationid);


--
-- TOC entry 4743 (class 2606 OID 16469)
-- Name: cardapplication fk_govidtype; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cardapplication
    ADD CONSTRAINT fk_govidtype FOREIGN KEY (gov_id_type) REFERENCES public.lookup_value(lookup_value_id) NOT VALID;


--
-- TOC entry 4744 (class 2606 OID 16463)
-- Name: lookup_value fk_lookuptype; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.lookup_value
    ADD CONSTRAINT fk_lookuptype FOREIGN KEY (lookup_type_id) REFERENCES public.lookup_type(lookup_id) NOT VALID;


-- Completed on 2025-07-04 18:48:08

--
-- PostgreSQL database dump complete
--

