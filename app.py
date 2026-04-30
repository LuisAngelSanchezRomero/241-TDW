from flask import Flask, render_template, request, redirect, url_for
import pyodbc

app = Flask(__name__)

def get_db_connection():
    # Configuración de conexión a SQL Server
    server = 'localhost,1433'
    database = 'RetoCRUD'
    username = 'sa'
    password = 'Luisanchez24'
    
    connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    
    try:
        conn = pyodbc.connect(connection_string)
        return conn
    except pyodbc.Error as e:
        print(f"Error conectando a la base de datos: {e}")
        return None

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = get_db_connection()
    if not conn:
        return "Error de conexión a la base de datos", 500
    
    query = request.args.get('q')
    cursor = conn.cursor()
    
    try:
        if query:
            cursor.execute("SELECT * FROM items WHERE name LIKE ?", f'%{query}%')
        else:
            cursor.execute("SELECT * FROM items")
        
        items = cursor.fetchall()
        conn.close()
        return render_template('index.html', items=items)
    except pyodbc.Error as e:
        conn.close()
        return f"Error en la consulta: {e}", 500

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    conn = get_db_connection()
    if not conn:
        return "Error de conexión a la base de datos", 500
    
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO items (name) VALUES (?)", name)
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    except pyodbc.Error as e:
        conn.close()
        return f"Error al insertar: {e}", 500

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db_connection()
    if not conn:
        return "Error de conexión a la base de datos", 500
    
    cursor = conn.cursor()
    
    if request.method == 'POST':
        name = request.form['name']
        try:
            cursor.execute("UPDATE items SET name = ? WHERE id = ?", name, id)
            conn.commit()
            conn.close()
            return redirect(url_for('index'))
        except pyodbc.Error as e:
            conn.close()
            return f"Error al actualizar: {e}", 500
    
    try:
        cursor.execute("SELECT * FROM items WHERE id = ?", id)
        item = cursor.fetchone()
        conn.close()
        return render_template('form.html', item=item)
    except pyodbc.Error as e:
        conn.close()
        return f"Error al consultar: {e}", 500

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    if not conn:
        return "Error de conexión a la base de datos", 500
    
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM items WHERE id = ?", id)
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    except pyodbc.Error as e:
        conn.close()
        return f"Error al eliminar: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)
