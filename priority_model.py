import pandas as pd
import numpy as np


class PriorityModel:

    def __init__(self, master_df, weekly_df):

        self.master = master_df.copy()
        self.weekly = weekly_df.copy()

    def build_pth_schedule(self):

        # Limpiar nombres de columnas
        self.master.columns = (
            self.master.columns
            .str.replace("\n", " ")
            .str.strip()
        )

        self.weekly.columns = (
            self.weekly.columns
            .str.replace("\n", " ")
            .str.strip()
        )

        # Información necesaria de Hoja1
        cols_master = [
            "Modelo",
            "Costo USD",
            "PTH",
            "PTH Min/Pc",
            "Inventario",
            "Consumo Diario"
        ]

        # Cruce Hoja3 + Hoja1
        df = self.weekly.merge(
            self.master[cols_master],
            on="Modelo",
            how="left",
            suffixes=("_weekly", "_master")
        )

        # Resolver columnas duplicadas
        if "Inventario_master" in df.columns:
            df["Inventario"] = df["Inventario_master"]

        if "Consumo Diario_master" in df.columns:
            df["Consumo Diario"] = df["Consumo Diario_master"]

        # Eliminar columnas auxiliares
        df = df.drop(
            columns=[
                "Inventario_weekly",
                "Inventario_master",
                "Consumo Diario_weekly",
                "Consumo Diario_master"
            ],
            errors="ignore"
        )

        # Ordenar secuencia por línea SMT
        df = df.sort_values(
            by=["Línea.", "Sec."]
        ).reset_index(drop=True)

        # Hora acumulada de terminación SMT
        df["Fin_SMT_Hr"] = (
            df.groupby("Línea.")["Hrs Totales"]
            .cumsum()
        )

        # Solo modelos que requieren PTH
        pth_df = df[
            df["PTH"]
            .astype(str)
            .str.strip()
            .str.lower()
            .isin(["sí", "si"])
        ].copy()

        # Tiempo requerido en PTH
        pth_df["Hrs_PTH"] = (
            pth_df["Orden (pcs)"]
            * pth_df["PTH Min/Pc"]
        ) / 60.0

        # Momento de llegada a PTH
        pth_df["Llegada_PTH_Hr"] = pth_df["Fin_SMT_Hr"]

        # Hora ideal de salida de PTH
        pth_df["Fin_PTH_Ideal_Hr"] = (
            pth_df["Llegada_PTH_Hr"]
            + pth_df["Hrs_PTH"]
        )

        # Cobertura de inventario
        pth_df["Dias_Cobertura"] = np.where(
            pth_df["Consumo Diario"] > 0,
            pth_df["Inventario"]
            / pth_df["Consumo Diario"],
            999.0
        )

        # Factores normalizados
        urgencia = 100 / (
            pth_df["Dias_Cobertura"] + 1
        )

        costo_norm = (
            pth_df["Costo USD"]
            / pth_df["Costo USD"].max()
        ) * 100

        rapidez_norm = (
            pth_df["Hrs_PTH"].min()
            / pth_df["Hrs_PTH"]
        ) * 100

        # Prioridad ajustada
        pth_df["Priority_Score"] = (
            urgencia * 0.75
            + costo_norm * 0.15
            + rapidez_norm * 0.10
        )

        return pth_df.sort_values(
            by="Llegada_PTH_Hr"
        ).reset_index(drop=True)

    def predict_collisions(self):

        pth_df = self.build_pth_schedule()

        smt1 = pth_df[
            pth_df["Línea."] == "SMT1"
        ]

        smt2 = pth_df[
            pth_df["Línea."] == "SMT2"
        ]

        conflictos = []

        for _, r1 in smt1.iterrows():

            for _, r2 in smt2.iterrows():

                inicio_choque = max(
                    r1["Llegada_PTH_Hr"],
                    r2["Llegada_PTH_Hr"]
                )

                fin_choque = min(
                    r1["Fin_PTH_Ideal_Hr"],
                    r2["Fin_PTH_Ideal_Hr"]
                )

                if inicio_choque < fin_choque:

                    if (
                        r1["Priority_Score"]
                        >= r2["Priority_Score"]
                    ):

                        ganador = r1["Modelo"]

                        motivo = (
                            f"Mayor prioridad "
                            f"({r1['Dias_Cobertura']:.1f}d cob. "
                            f"vs {r2['Dias_Cobertura']:.1f}d)"
                        )

                    else:

                        ganador = r2["Modelo"]

                        motivo = (
                            f"Mayor prioridad "
                            f"({r2['Dias_Cobertura']:.1f}d cob. "
                            f"vs {r1['Dias_Cobertura']:.1f}d)"
                        )

                    conflictos.append({
                        "Hora_Convergencia":
                            round(inicio_choque, 2),

                        "Horas_Traslape":
                            round(
                                fin_choque
                                - inicio_choque,
                                2
                            ),

                        "Lote_SMT1":
                            f"{r1['Modelo']} "
                            f"(Sec.{r1['Sec.']})",

                        "Lote_SMT2":
                            f"{r2['Modelo']} "
                            f"(Sec.{r2['Sec.']})",

                        "Prioridad_PTH":
                            ganador,

                        "Justificacion":
                            motivo
                    })

        return pth_df, pd.DataFrame(conflictos)