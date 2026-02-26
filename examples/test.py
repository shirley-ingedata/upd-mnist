import duckdb

con = duckdb.connect("outputs/mnist.upd")
print(con.execute("SHOW TABLES").fetchall())