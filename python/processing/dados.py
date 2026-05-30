import asyncio
import pathlib

import pandas as pd

ROOT_DIR = pathlib.Path(__file__).resolve().parents[2]

arquivo_csv = ROOT_DIR / 'data' / 'input' / 'info.csv'


async def dados():
    try:
        df = pd.read_csv(arquivo_csv)
        df = df.fillna("N/A")
        if 'data' in df.columns:
            df['data'] = pd.to_datetime(df['data'], dayfirst=True, errors='coerce')

        resumo = f"""

        Período:
        {df["data"].min()} até {df["data"].max()}

        Total de registros:
        {len(df)}

        Temperatura média:
        {df["temp_media"].mean():.2f}°C

        Temperatura máxima:
        {df["maxima"].max():.2f}°C

        Temperatura mínima:
        {df["minima"].min():.2f}°C

        Precipitação média:
        {df["precip"].mean():.2f} mm

        Umidade relativa média:
        {df["um_relativa"].mean():.2f}%

        Velocidade média do vento:
        {df["vel_vento"].mean():.2f} km/h
        """

        return resumo
    except FileNotFoundError as e:
        raise FileNotFoundError(f"O arquivo não foi encontrado: {arquivo_csv}") from e
    except KeyError as e:
        raise KeyError(f"Coluna faltando nos dados: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Erro ao ler o arquivo de dados: {e}") from e


if __name__ == "__main__":
    resultado = asyncio.run(dados())
    print(resultado)
