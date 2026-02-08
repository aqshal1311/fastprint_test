# Menggunakan pymysql sebagai pengganti mysqlclient
import pymysql

# Patch version agar kompatibel dengan Django
pymysql.version_info = (2, 2, 1, "final", 0)
pymysql.__version__ = "2.2.1"
pymysql.install_as_MySQLdb()
