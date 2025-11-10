import pandas as pd
import sys

# --- CONSTANTES DE ARCHIVO Y COLUMNAS CORREGIDAS ---
INPUT_FILE = "transactions_50k.jsonl"
OUTPUT_FILE = "summary_view.parquet"

# Nombres de columnas actualizados para coincidir con la lista de columnas cargadas:
# Columnas disponibles: ['id', 'created_at', 'updated_at', 'status', 'payment_method_type', 'amount_in_cents']

DATE_COLUMN = 'created_at'             # Nombre real para la fecha de la transacción
CARD_BIN_COLUMN = 'payment_method_type' # USAMOS ESTA COLUMNA COMO EL IDENTIFICADOR DEL "BIN"
AMOUNT_COLUMN = 'amount_in_cents'      # Nombre real para el monto
STATUS_COLUMN = 'status'               
APPROVED_STATUS_VALUE = 'APROBADA'

# Nueva columna auxiliar para el BIN, ya que no hay 'card_number'
BIN_COLUMN = 'BIN' 


def process_transactions():
    """
    Procesa el archivo JSONL de transacciones, genera una vista agregada 
    por BIN y día, y la guarda en formato Parquet.
    """
    print(f"Iniciando el procesamiento de {INPUT_FILE}...")
    
    # --- 1. Leer el archivo de entrada (CORRECCIÓN CLAVE: lines=True) ---
    try:
        df = pd.read_json(INPUT_FILE, lines=True) 
    except Exception as e:
        print(f"Error al leer el archivo JSON: {e}")
        sys.exit(1)

    print(f"Registros leídos: {len(df)}")
    
    # --- 2. Preparar datos para el resumen (Extracción y Transformación) ---
    
    # 2.1. Extracción del "BIN" (usando 'payment_method_type' como base)
    if CARD_BIN_COLUMN not in df.columns:
        print(f"Error: La columna BIN base '{CARD_BIN_COLUMN}' no se encontró.")
        sys.exit(1)
        
    # Como la columna real 'card_number' no existe, usaremos 'payment_method_type' 
    # como la clave para agrupar (nuestro "BIN").
    df[BIN_COLUMN] = df[CARD_BIN_COLUMN].astype(str)
    
    # 2.2. Validación y Extracción del Día (Fecha) de la Transacción
    if DATE_COLUMN not in df.columns:
        print(f"Error: La columna de fecha '{DATE_COLUMN}' no se encontró.")
        sys.exit(1)
        
    df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN], errors='coerce', utc=True)
    
    # Filtrar transacciones sin fecha válida (si hay NaT)
    df.dropna(subset=[DATE_COLUMN], inplace=True)
    df['Dia_Fecha_Transaccion'] = df[DATE_COLUMN].dt.date 
    
    # Convertir el monto de centavos a una unidad estándar para la suma.
    # Esto asume que el monto en el JSONL está en centavos.
    df[AMOUNT_COLUMN] = df[AMOUNT_COLUMN] / 100 
    
    # --- 3. Generar la vista agregada (Agregación) ---
    
    # Crear columna booleana/entera para transacciones aprobadas
    df['is_approved'] = (df[STATUS_COLUMN] == APPROVED_STATUS_VALUE).astype(int)
    
    # Función lambda para calcular el monto total *SOLO* de transacciones aprobadas
    # Multiplica el monto por 1 (si fue aprobado) o 0 (si fue rechazado) y luego suma
    def calculate_approved_amount(series):
        is_approved_series = df.loc[series.index, 'is_approved']
        return (series * is_approved_series).sum()

    summary_df = df.groupby([BIN_COLUMN, 'Dia_Fecha_Transaccion']).agg(
        Cantidad_Transacciones_Aprobadas=('is_approved', 'sum'),
        Monto_Total_Aprobado=(AMOUNT_COLUMN, calculate_approved_amount)
    ).reset_index()
    
    final_view = summary_df[[
        BIN_COLUMN, 
        'Dia_Fecha_Transaccion', 
        'Cantidad_Transacciones_Aprobadas', 
        'Monto_Total_Aprobado'
    ]].rename(columns={BIN_COLUMN: 'BIN'})

    print(f"Vista de resumen generada con {len(final_view)} filas.")
    
    # --- 4. Guardar la vista en formato Parquet ---
    
    try:
        final_view.to_parquet(OUTPUT_FILE, index=False, engine='pyarrow')
    except Exception as e:
        print(f"Error al guardar el archivo Parquet: {e}")
        sys.exit(1)
    
    print(f"Vista de resumen guardada exitosamente en {OUTPUT_FILE}")
    print("\nProceso finalizado. El resultado está en summary_view.parquet.")

if __name__ == "__main__":
    process_transactions()