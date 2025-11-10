import pandas as pd

OUTPUT_FILE = "summary_view.parquet"

def analyze_summary_file():
    """
    Lee el archivo Parquet de resumen y muestra su contenido y estructura.
    """
    try:
        # Leer el archivo Parquet
        summary_df = pd.read_parquet(OUTPUT_FILE, engine='pyarrow')
        
        print("\n--- Vista Previa del Archivo Parquet ---")
        
        # Mostrar las primeras 5 filas para ver la estructura de los datos
        print("\nPrimeras 5 filas (summary_df.head()):")
        print(summary_df.head())
        
        # Mostrar la estructura y tipos de datos de las columnas
        print("\nInformación de las columnas (summary_df.info()):")
        summary_df.info()
        
        # Mostrar estadísticas descriptivas básicas
        print("\nEstadísticas del Monto Total Aprobado (summary_df['Monto_Total_Aprobado'].describe()):")
        print(summary_df['Monto_Total_Aprobado'].describe())

    except FileNotFoundError:
        print(f"\nError: El archivo {OUTPUT_FILE} no fue encontrado.")
    except Exception as e:
        print(f"\nError al leer el archivo Parquet: {e}")

if __name__ == "__main__":
    # Asegúrate de que esta llamada se ejecute después de que se haya creado el archivo.
    analyze_summary_file()