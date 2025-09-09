from db_config import init_empty_tables

def migrate_new_tables():
    try:
        init_empty_tables()
        print(f"\033[92mINFO\033[0m:     Databases added succesfully...")
    except Exception as err:
        print(f"\033[91mWARN\033[0m:     Cannot find database\n\n {err}")

if __name__ == "__main__":
    migrate_new_tables()