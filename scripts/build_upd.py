import argparse
import duckdb

from pathlib import Path

def main():
   parser = argparse.ArgumentParser(description="Build MNIST UPD")
   parser.add_argument("--output", required=True)
   args = parser.parse_args()
   output = Path(args.output)
   con = duckdb.connect(output)

   with open("schemas/upd_v1.sql") as f:
      con.execute(f.read())

   con.execute("""
      INSERT INTO metadata VALUES
      ('Schema-Type', 'Universal Portable Dataset'),
      ('Schema-Version', '1.0'),
      ('Schema-Flavor', 'Vanilla'),
      ('Schema-Built-By', 'build_upd.py');
   """)

   print(f"UPD created at {output}")

if __name__ == "__main__":
   main()
