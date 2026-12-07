# Mapa da Consulta · V0.2.2 experimental

Demonstração local para organizar relatos fictícios em uma linha do tempo editável.

## Rodar

Com Python 3.10 ou superior, extraia o ZIP, abra o terminal na pasta `mapa-da-consulta` e rode:

```sh
python -m pip install -r requirements.txt
python -m uvicorn app:app
```

Abra http://127.0.0.1:8000 e selecione **Usar exemplo fictício**. A documentação interativa está em http://127.0.0.1:8000/docs.

Consulte [ROTEIRO.md](ROTEIRO.md) para o escopo e as próximas etapas.

## Extração de texto corrido

Selecione **Texto corrido (experimental)**. Informe a data de referência
para resolver expressões como “ontem”. Na tela de revisão, confira cada
trecho original, ajuste datas e textos e copie o resumo. Use os controles
para adicionar, remover ou dividir acontecimentos. Ao dividir, os dois itens
mantêm acesso ao trecho original para conferência.

A rota `POST /v1/extrair-eventos` recebe `relato` e `data_referencia`
(AAAA-MM-DD ou nulo). Ela devolve sugestões em ordem de menção.
O resumo exibe primeiro os acontecimentos com data, em ordem cronológica.

Este protótipo usa regras locais. A divisão de frases é aproximada e
pode juntar acontecimentos quando a segunda menção não tem marcador
temporal. A extração e o resumo devem ser revisados pela pessoa.
Use apenas relatos fictícios nesta etapa.

## Avaliação

A execução local dos 14 relatos de `casos-sinteticos.json` coincidiu
com o gabarito dos 22 eventos. O conjunto orientou a implementação e
serve como teste de regressão. A avaliação com modelo de IA ainda está
pendente. Consulte `avaliacao.md` para o protocolo de comparação.
