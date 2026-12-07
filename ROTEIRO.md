# Mapa da Consulta

Desenvolvido por Rafael Ricardo Mayer · Projeto independente

O Mapa da Consulta ajuda a pessoa a organizar o que quer contar numa consulta. A pessoa escreve os acontecimentos em linguagem livre, revisa a ordem e leva um resumo com suas próprias palavras.

## Roteiro

| Etapa | Entrega | Critério de conclusão |
|---|---|---|
| 0.1 · Protótipo local | Formulário em português, API FastAPI, linha do tempo editável e resumo para copiar | Um relato fictício vira um resumo revisado. Datas incertas permanecem visíveis e cada item conserva seu trecho original. |
| 0.2 · Piloto de IA | Extração de eventos de texto corrido, com suporte a referências como “ontem”, “na quarta” e “acho que foi de manhã” | Cada sugestão aponta para um trecho literal. Datas relativas usam uma data de referência informada pela pessoa. Casos ambíguos seguem para revisão. |
| 0.3 · Validação de uso | Testes com relatos sintéticos, teclado e leitor de tela | A pessoa consegue corrigir datas e frases, recuperar o texto original e levar o resumo sem ajuda. |
| 0.4 · Piloto controlado | Revisão de privacidade e do fluxo de compartilhamento antes de qualquer uso com relatos reais | A pessoa sabe quais dados saem do dispositivo, pode revisar o conteúdo e decide se compartilha. |

## Primeira versão

- `GET /` abre a demonstração. `GET /docs` abre a documentação interativa.
- `POST /v1/linha-do-tempo` recebe o campo `relato`, com um acontecimento por linha.
- Datas no início da linha no formato `AAAA-MM-DD` são organizadas cronologicamente. Os demais itens ficam na ordem em que foram escritos, com a data em aberto.
- O protótipo processa o relato na memória e funciona localmente, sem banco de dados ou serviço externo de IA. Use somente exemplos fictícios nesta etapa.
- A pessoa pode corrigir o texto e a data exibidos e copiar o resumo. O trecho original segue disponível para conferência.
- O resumo serve para preparar a conversa. Diagnóstico, triagem e recomendações de tratamento estão fora do escopo do produto.

## Próxima tarefa de desenvolvimento

Montar um conjunto sintético com texto corrido, mais de um evento por frase, referências relativas e ordem invertida. Usar o conjunto para comparar a saída da IA com os trechos originais e medir quantas sugestões precisam de correção.
