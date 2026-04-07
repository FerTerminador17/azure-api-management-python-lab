# azure-api-management-python-lab
Implementação de API Gateway com Azure APIM, segurança OAuth2 e Backend em Python Flask.


# ☁️ Azure API Management & Python Flask Security Lab

Este projeto demonstra a implementação de um ecossistema completo de APIs na Microsoft Azure, integrando um backend em Python com camadas de gerenciamento e segurança avançada.

## 🚀 Tecnologias Utilizadas
- **Backend:** Python 3.12 com Flask
- **Servidor WSGI:** Gunicorn
- **API Gateway:** Azure API Management (APIM)
- **Hospedagem:** Azure App Service (Linux)
- **Autenticação:** OAuth2 via Microsoft Entra ID (Azure AD)
- **Testes:** Postman

## 🛠️ Desafios Técnicos e Soluções (Insights)
Durante o desenvolvimento, foram aplicados conhecimentos de nível **N3** para resolver problemas reais de infraestrutura:

1. **Configuração de Startup:** Ajuste manual do comando de inicialização no Azure para suportar o Gunicorn e servir a aplicação Flask corretamente.
2. **Políticas de Rota (Rewrite URL):** Implementação de políticas no APIM para tratar erros 404, garantindo que o gateway redirecionasse as chamadas externas para a raiz (`/`) do backend.
3. **Segurança OAuth2:** Configuração do fluxo de *Client Credentials*, permitindo a geração de tokens JWT via Postman para consumo seguro da API.

## 📈 Resultados
A API foi validada com sucesso, retornando dados estruturados em JSON e protegida por chaves de assinatura e tokens de acesso.

---
*Projeto desenvolvido por Erlan Fernando Rosado (Fer) como parte do desafio prático da DIO.*
1. Print da Geração do Token (OAuth2)
Este print mostra que você sabe configurar segurança corporativa. O recrutador vai ver:

Método POST: Correto para OAuth2.

Parâmetros de Body: client_id, client_secret, grant_type, scope.

200 OK: Sucesso!

access_token: O "crachá" JWT que você gerou via Microsoft Entra ID (Azure AD).
<img width="1146" height="952" alt="image" src="https://github.com/user-attachments/assets/53bb14f3-3091-4ae7-aa05-fe5f79031df9" />

2. Print do Consumo da API (Sucesso Total!)
Este é o print mais importante, porque ele resume tudo. O recrutador vai ver:

A URL do Gateway: apim-nando-dev-001.azure-api.net.

Authorization: Você está usando o Bearer Token que gerou no print anterior.

200 OK: Sucesso total!

O JSON Personalizado: "Ola Erlan! Seu Python no Azure esta funcionando!".
<img width="1146" height="952" alt="image" src="https://github.com/user-attachments/assets/a92a4509-5002-425a-a107-4ba1fded3357" />

