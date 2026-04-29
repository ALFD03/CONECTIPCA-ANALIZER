
#!  ---------- Librerias ----------

import psycopg2 as sql
HOST = "186.167.80.70"
PORT = "5423"
USER = "postgres"
PASSWORD = "con3cT1sp.++"

def Create_Role(psql):
    cursor = psql.cursor()
    cursor.execute("CREATE ROLE conectipca WITH LOGIN SUPERUSER CREATEDB CREATEROLE INHERIT REPLICATION BYPASSRLS CONnECTION LIMIT 30 PASSWORD 'con3cT1sp.++';")
    cursor.close()
    psql.commit()

def Create_Data_Base():
    psql = sql.connect(
        host= HOST,
        port= PORT,
        user= USER,
        password= PASSWORD,
        database= 'postgres'
    )
    psql.autocommit = True
    cursor = psql.cursor()
    cursor.execute("""
            CREATE DATABASE conectipca_analizer
                WITH
                OWNER = conectipca
                ENCODING = 'UTF8'
                LC_COLLATE = 'en_US.UTF8'
                LC_CTYPE = 'en_US.UTF-8'
                CONNECTION LIMIT = -1 
                TEMPLATE template0;
    """)
    cursor.execute("""
            GRANT TEMPORARY, CONNECT ON DATABASE  conectipca_analizer TO PUBLIC;
            GRANT ALL ON DATABASE conectipca_analizer TO conectipca;
            ALTER DEFAULT PRIVILEGES FOR ROLE postgres REVOKE ALL ON TABLES FROM postgres;   
    """)
    cursor.close()
    psql.close()

def Create_Table_Device(psql):
    cursor = psql.cursor()
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS public.devices 
            (
                device_name character varying(128) COLLATE pg_catalog.default,
                device_code integer NOT NULL GENERATED ALWAYS AS IDENTITY (INCREMENT 1 START 1 MINVALUE 1 MAXVALUE 2147483647 CACHE 1),
                CONSTRAINT devices_pkey PRIMARY KEY (device_code)
            )
            TABLESPACE pg_default;
            ALTER TABLE IF EXISTS public.devices
                OWNER TO postgres;
        """)
    cursor.close()
    psql.commit()

def Create_Table_Items(psql):
    cursor = psql.cursor()
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS public.items
            (
                item_name character varying(128) COLLATE pg_catalog.default,
                device_name character varying (128) COLLATE pg_catalog.default,
                item_code integer NOT NULL,
                item_type integer,
                CONSTRAINT items_pkey PRIMARY KEY (item_code)
            )
            TABLESPACE pg_default;
            ALTER TABLE IF EXISTS public.items OWNER to postgres;
        """)
    cursor.close()
    psql.commit()

#?  ---------- Base de Datos ----------

#*      ---------- Base de Datos ZABBIX ----------
zabbix = sql.connect(
    host = HOST,
    port = PORT,
    database = "zabbix",
    user = USER,
    password = PASSWORD,
)
#*      ---------- Base de Datos CONECTIPCA ANALIZER ----------
try:
    psql = sql.connect(
        host = HOST,
        port = PORT,
        database = "conectipca_analizer",
        user = "conectipca",
        password = PASSWORD,
    )

    psql.cursor().execute("SELECT * FROM devices")
    psql.cursor().execute("SELECT * FROM items")
    psql.cursor().close()

except:
    try:
        psql = sql.connect(
            host = HOST,
            port = PORT,
            user = USER,
            password = PASSWORD
        )
    
    #!  ---------- Creacion de Role ----------
    
        Create_Role(psql)

        psql = sql.connect(
            host = HOST,
            port = PORT,
            user = "conectipca",
            password = PASSWORD,
            database = "conectipca_analizer"
        )

        Create_Table_Device(psql)
        Create_Table_Items(psql)

    except:
            #!  ---------- Creacion de Base de Datos ----------
        Create_Data_Base()
            
        psql = sql.connect(
            host = HOST,
            port = PORT,
            database = "conectipca_analizer",
            user = "conectipca",
            password = "con3cT1sp.++",
        )
            #!  ---------- Creacion de Tablas ----------

        Create_Table_Device(psql)
        Create_Table_Items(psql)
