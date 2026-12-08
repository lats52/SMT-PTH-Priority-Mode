# Proyecto: Priorización SMT -> PTH

## Requisitos
Instalar las dependencias necesarias ejecutando:
pip install -r requirements.txt

## Ejecución
Desde la raíz de esta carpeta, ejecutar en la terminal:
python main.py

## Autor

Luis Alberto

## Objetivo

Desarrollar un sistema de apoyo a decisiones para determinar qué orden debe ingresar primero al proceso PTH cuando dos líneas SMT comparten el mismo recurso.

## Problema

La planta cuenta con dos líneas SMT:

SMT1
      \
       -----> PTH
      /
SMT2

Cuando ambas líneas terminan órdenes simultáneamente, se genera un conflicto de utilización del recurso PTH.

## Solución

El sistema analiza:

- Inventario
- Consumo Diario
- Costo del modelo
- Tiempo de proceso PTH
- Secuencia de producción

Y recomienda qué orden debe tener prioridad.

## Arquitectura

DataLoader
↓
DataCleaner
↓
ProductionAnalyzer
↓
PriorityModel

## Archivos principales

### data_loader.py

Carga la información desde Excel.

### data_cleaner.py

Limpia y valida los datos.

### production_analyzer.py

Genera indicadores de producción.

### priority_model.py

Detecta convergencias SMT-PTH y asigna prioridad.

## Archivo de entrada

SMT.xlsx

## Ejecución

Abrir una terminal y ejecutar:

py main.py

## Resultado esperado

El sistema genera:

- Cronograma PTH
- Alertas de convergencia
- Prioridades recomendadas
- Evaluación de conflictos

## Primera versión del proyecto

Versión 1.0

Diciembre 2026