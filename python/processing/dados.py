import pandas as pd
import asyncio


async def dados():

    try:
        df = pd.read_csv("data/input/info.csv")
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
    
    except Exception as e:
        print(f"O arquivo 'data/input/info.csv' não foi encontrado: {e}")



    except KeyError as e:
        print(f"ocorreu algum erro: {e}")







if __name__ == "__main__":
    resultado = asyncio.run(dados())
    print(resultado)