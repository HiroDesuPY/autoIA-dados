import httpx
import asyncio







class IA:
    def __init__(self):
        self.url = 'http://localhost:5678/webhook-test/1c75f523-6a1e-4870-b1af-9c335edafc2c'


    async def prompt(self, pergunta, id):
        payload = {
            'user_message': pergunta,
            'sessionId': id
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
                    return data.get('response', 'Resposta não encontrada')
                

                else:
                    return f'Aviso: não respondeu com sucesso. texto: {response.text}'
                
            else:
                return f'Erro: status code {response.status_code}. texto: {response.text}'


        except httpx.RequestError as e:
            return f'Erro de requisição: {str(e)}'





if __name__ == "__main__":
    ia = IA()
    pergunta = 'Pode me dizer como que estão os dados de temperatura média, máxima e mínima, umidade relativa, velocidade do vento e precipitação média?'
    resultado = asyncio.run(ia.prompt(pergunta, '12345'))
    print(resultado)