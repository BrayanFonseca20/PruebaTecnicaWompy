# 📊 Generador de Vista Resumen de Transacciones

Este proyecto procesa un archivo de transacciones (`.jsonl`) y genera una **vista de resumen** agregada por día y BIN
(identificador de método de pago), mostrando la cantidad y el monto total de transacciones aprobadas.

---

## 🚀 Objetivo
Crear una vista que consolide información clave de las transacciones para análisis posteriores, almacenándola en formato **Parquet** para un acceso eficiente.

---

## 🧩 Estructura del proyecto

├── generate_summary.py # Script principal del procesamiento
├── transactions_50k.jsonl # Archivo de entrada (datos fuente)
├── summary_view.parquet # Archivo de salida (resultado)
├── requirements.txt # Dependencias necesarias
└── README.md # Este documento

## ⚙️ Requisitos previos
- Python **3.8 o superior**
- Librerías indicadas en `requirements.txt`

Para instalarlas, ejecuta:
pip install -r requirements.txt

Dependencias incluidas:
pandas
pyarrow

🧠 Descripción del proceso
El script:

Lee el archivo transactions_50k.jsonl usando pandas (formato JSON por líneas).
Convierte la fecha (created_at) al tipo datetime.
Crea una columna auxiliar BIN usando el campo payment_method_type (ya que no existe card_number).
Filtra y agrupa los datos por BIN y día.
Cuenta las transacciones aprobadas (status == 'APROBADA').
Suma el monto total aprobado (conversión de centavos a unidades).
Genera y guarda la vista en formato summary_view.parquet.

🧾 Ejecución
Desde la terminal, dentro del directorio del proyecto:
bash
Copiar código
python generate_summary.py
Esto:

Lee el archivo transactions_50k.jsonl
Procesa los datos
Genera el archivo summary_view.parquet con la vista agregada.

📄 Estructura del resultado
El archivo summary_view.parquet contiene las siguientes columnas:

Columna	Descripción
BIN	Identificador del método de pago (usado como BIN)
Dia_Fecha_Transaccion	Fecha de la transacción (solo día)
Cantidad_Transacciones_Aprobadas	Número de transacciones con estado "APROBADA"
Monto_Total_Aprobado	Suma total de los montos aprobados (en unidades monetarias)

🧪 Ejemplo de salida
BIN	Dia_Fecha_Transaccion	Cantidad_Transacciones_Aprobadas	Monto_Total_Aprobado
CREDIT_CARD	2025-11-08	154	17842.55
NEQUI	2025-11-08	93	7420.00

🌀 Notas adicionales
El script es idempotente: al ejecutarse varias veces sobre el mismo archivo de entrada, genera siempre el mismo resultado.
Si alguna columna esperada no existe, el programa mostrará un mensaje de error y se detendrá.
Los montos se convierten de centavos a unidades dividiendo entre 100.

👨‍💻 Autor
Proyecto desarrollado por Brayan Fonseca como parte de un ejercicio de procesamiento de datos en Python.

📚 Licencia
Este proyecto se distribuye bajo proceso de seleccion Wompy. 


