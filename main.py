from src.data_loader import DataLoader
from src.data_cleaner import DataCleaner
from src.production_analyzer import ProductionAnalyzer
from src.priority_model import PriorityModel

# ==========================
# CARGAR DATOS
# ==========================

loader = DataLoader("data/SMT.xlsx")

master_df = loader.load_master_data()

print()
print("COLUMNAS ORIGINALES DE HOJA1")
print(master_df.columns.tolist())

print()
print("PRIMERAS FILAS DE HOJA1")
print(master_df.head())
print()

weekly_df = loader.load_weekly_plan()


# ==========================
# LIMPIAR DATOS
# ==========================

cleaner = DataCleaner(master_df)

# Eliminar columnas vacías tipo "Unnamed"
cleaner.remove_empty_columns()

# Mostrar valores vacíos por columna
print("VALORES VACÍOS POR COLUMNA")
print("-" * 40)

print(cleaner.check_missing_values())

print()

# Mostrar filas con datos faltantes
print("FILAS CON DATOS FALTANTES")
print("-" * 40)

print(cleaner.find_missing_rows())

print()

# Revisar duplicados
print("REGISTROS DUPLICADOS")
print("-" * 40)

print(cleaner.check_duplicates())

print()

# Obtener DataFrame limpio
df_clean = cleaner.get_clean_data()

print()
print("COLUMNAS DESPUES DE LIMPIAR")
print(df_clean.columns.tolist())
print()

# Mostrar dimensiones finales
print("DIMENSIONES FINALES")
print("-" * 40)

print(df_clean.shape)

print()

# Mostrar primeras filas
print("PRIMERAS FILAS")
print("-" * 40)

print(df_clean.head())

print()
print("ANALISIS DE PRODUCCION")
print("=" * 40)

analyzer = ProductionAnalyzer(df_clean)

print()
print("Total de modelos:")
print(analyzer.get_total_models())

print()
print("Modelo más caro:")
print(analyzer.get_most_expensive_model())

print()
print("Modelo SMT más lento:")
print(analyzer.get_slowest_smt_model())

print()
print("Modelo PTH más lento:")
print(analyzer.get_slowest_pth_model())

print()
print("Modelos que requieren PTH:")
print(analyzer.count_pth_required())

print()
print("Modelos que NO requieren PTH:")
print(analyzer.count_pth_not_required())


# ==========================
# Prioridad del modelo
# ==========================

modelo = PriorityModel(master_df, weekly_df)
cronograma_pth, alertas = modelo.predict_collisions()

print("\n=== ALERTAS DE CONVERGENCIA EN LÍNEA PTH ===")
print(alertas.to_string(index=False))
