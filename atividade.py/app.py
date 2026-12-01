import mysql.connector
from crud import Crud

conexao = mysql.connector.connect(
    host='localhost',
    user='aluno_python',
    password='senha123',
    database='cadastro',
    port=3306
)
cursor = conexao.cursor()

a = Crud()

comando = a.unir()
print(comando)
cursor.execute(comando)

resultado = cursor.fetchall()
for i in resultado:
    print(i)