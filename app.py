from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host='localhost',
        port=3306,
        user="root",
        password="senai",
        database="bdprodutos"
    )


@app.route('/')
def index():
    return render_template("produtos/cadastrar.html")


@app.route('/produtos/cadastrar', methods=['GET', 'POST'])
def cadastrarProduto():
    if request.method == 'POST':
        nome       = request.form["nome"]
        descricao  = request.form["descricao"]
        preco      = request.form["preco"]
        fabricante = request.form["fabricante"]

        try:
            conn = get_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO TBPRODUTOS (NOME,DESCRICAO,PRECO,FABRICANTE)
                VALUES (%s, %s, %s, %s)
            """
            valores = (nome, descricao, preco, fabricante)

            cursor.execute(sql, valores)
            conn.commit()

        except Exception as e:
            if 'conn' in locals():
                conn.rollback()
            return f"""
            <script>
                alert('Erro ao cadastrar produto: {str(e)}');
                window.history.back();
            </script>
            """

        finally:
            if 'cursor' in locals():
                cursor.close()
            if 'conn' in locals():
                conn.close()

        return """
            <script>
                alert('Produto cadastrado com sucesso!');
                window.location.href = '/produtos/cadastrar';
            </script>
        """

    else:
        return render_template("produtos/cadastro.html")
    
@app.route('/produtos')
def listarProdutos():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        sql = "SELECT * FROM TBPRODUTOS"
        cursor.execute(sql)

        produtos = cursor.fetchall()
        conn.close()

        return render_template("produtos/lista-produtos.html", produtos=produtos)
    except Exception as e:
        return f"Erro ao listar produtos: {str(e)}"
    
if __name__ == '__main__':
    app.run(debug=True)