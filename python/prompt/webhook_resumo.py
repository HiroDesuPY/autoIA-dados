import asyncio
from python.processing.dados import dados
import httpx
import uuid



class IAresumo:
    def __init__(self):
        self.url = 'http://localhost:5678/webhook-test/1f0e60d6-2ce1-4b6e-ab30-8810802e1647'

    async def gerar_resumo(self):

        resumos_dados = await dados()


        payload = {
            'user_message': f"""
            Você é um analista de dados climáticos.

            Analise os dados abaixo e gere um relatório profissional.

            IMPORTANTE:
            - Não invente valores
            - Não troque colunas
            - Use apenas os dados fornecidos
            - Seja objetivo
            - Explique tendências relevantes

            Significado das colunas:

            - precip = precipitação
            - maxima = temperatura máxima
            - minima = temperatura mínima
            - temp_media = temperatura média
            - um_relativa = umidade relativa
            - vel_vento = velocidade do vento
            - horas_insol = horas de insolação

            Dados analisados:

            {resumos_dados}

            Gere:
            1. Resumo executivo
            2. Principais estatísticas
            3. Curiosidades relevantes
            4. Não invente tendências não presentes nos dados
            5. Não assuma crescimento temporal sem cálculo explícito
            """,
            'sessionId': str(uuid.uuid4())
        }

        headers = {
            'Content-Type': 'application/json'
        }



        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.url,
                    json=payload,
                    headers=headers,
                    timeout=None
                )


            if response.status_code == 200:
                content_type = response.headers.get('Content-Type', '')

                if 'application/json' in content_type:
                    data = response.json()

                    return data.get('output', 'resposta não encontrada')
                

                else:
                    return f'Aviso: não respondeu com sucesso. texto: {response.text}'
                
            else:
                return f'Erro: status code {response.status_code}. texto: {response.text}'
            
        except httpx.RequestError as e:
            return f'Erro de requisição: {str(e)}'


if __name__ == "__main__":
    ia_resumo = IAresumo()
    resultado = asyncio.run(ia_resumo.gerar_resumo())
    print(resultado)