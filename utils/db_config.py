import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

DBNAME = os.getenv("DBNAME")
USER = os.getenv("USER")
PASS = os.getenv("PASS")
HOST = os.getenv("HOST")
PORT = os.getenv("PORT")

emp_db_exists = False

def get_db_connection():
    conn = psycopg2.connect(
        dbname=DBNAME,
        user=USER,
        password=PASS,
        host=HOST,
        port=PORT
    )

    return conn

def init_db():
    conn = psycopg2.connect(
        user=USER,
        password=PASS,
        host=HOST,
        port=PORT,
        dbname="postgres"
    )
    conn.autocommit = True

    global emp_db_exists

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s;", [DBNAME])
        if not cursor.fetchone():
            cursor.execute(f"CREATE DATABASE {DBNAME}")
            emp_db_exists = True
            print("\033[92mINFO\033[0m:     DATABASES CREATED.")
        else:
            print("\033[92mINFO\033[0m:     DATABASE ALREADY CREATED.")
    except Exception as err:
        print(f"Cannot initialize database\n\n {err}")
    finally:
        conn.close()

def init_empty_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        print("\033[92mINFO\033[0m:     Creating empty tables....")
        # Step 1: Create ENUM types if they don't exist
        cursor.execute("""
        DO $$
        BEGIN
            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'loan_amount') THEN
                CREATE TYPE loan_amount AS ENUM ('5L', '5L-10L', '10L-15L', '15L+');
            END IF;

            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'funds_requirement') THEN
                CREATE TYPE funds_requirement AS ENUM ('Immediate', '1-3 months', 'Exploring');
            END IF;

            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'monthly_income') THEN
                CREATE TYPE monthly_income AS ENUM ('25k', '25K-50K', '50K-1L', '1L-2L', '2L+');
            END IF;

            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'employment_type') THEN
                CREATE TYPE employment_type AS ENUM ('SALARIED', 'SELF-EMPLOYED', 'PROFESSIONAL', 'RETIRED');
            END IF;

            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'preferred_tenure') THEN
                CREATE TYPE preferred_tenure AS ENUM ('SHORT-TERM', 'MEDIUM-TERM', 'LONG-TERM');
            END IF;

            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'intrest_type') THEN
                CREATE TYPE intrest_type AS ENUM ('FIXED', 'FLOATING', 'FLEXIBLE EMI');
            END IF;
        END
        $$;
        """)

        # Step 2: Create the table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS PERSONAL_LOAN_INQUIRY (
            _id SERIAL PRIMARY KEY,
            NAME VARCHAR(50) NOT NULL,
            LOAN_AMOUNT_REQUIRED loan_amount,
            FUNDS_REQUIREMENT funds_requirement,
            MONTHLY_INCOME monthly_income,
            EMPLOYEMENT_TYPE employment_type,
            COMPANY_NAME VARCHAR(50),
            DESIGNATION VARCHAR(40),
            BUSINESS_TYPE VARCHAR(40),
            PINCODE VARCHAR(15),
            INSTRUCTIONS VARCHAR(1000),
            PHNNO VARCHAR(15),
            isPhnVerified BOOLEAN DEFAULT FALSE,
            ADVISOR_REFFERAL VARCHAR(50),
            PREFERRED_TENURE preferred_tenure,
            INTREST_TYPE intrest_type,
            PAN_CARD VARCHAR(50),
            ADHAAR_CARD VARCHAR(50),
            PROOF_OF_INCOME VARCHAR(50),
            PROOF_OF_RESIDENCE VARCHAR(50)
        )
        """)

        conn.commit()
        print("\033[92mINFO\033[0m:     TABLES CREATED")

    except Exception as err:
        conn.rollback()
        print(f"\033[91mWARN\033[0m:     Cannot create empty tables")
        print(f"\033[93mERR\033[0m:      {err}")
    finally:
        conn.close()


def setup_db_env():
    print("\033[92mINFO\033[0m:     INITIALIZING DATABASE...")
    
    global emp_db_exists
    init_db()
    if emp_db_exists:
        init_empty_tables()

