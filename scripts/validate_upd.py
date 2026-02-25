import duckdb
import sys

REQUIRED_TABLES = {
   "metadata",
   "datasets",
   "medias",
   "entries",
   "annotations"
}

def main():
   con = duckdb.connect(":memory:")
   tables = {t[0] for t in con.execute("SHOW TABLES").fetchall()}

   missing = REQUIRED_TABLS - tables
   if missing:
      print(f"Missing tables : {missing}")
      sys.exit(1)

   print("UPD schema validation OK")

if __name__ == "__main__"
   main()
