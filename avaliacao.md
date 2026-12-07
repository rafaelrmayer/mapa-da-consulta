# Mapa da Consulta · Avaliação do piloto 0.2
Desenvolvido por Rafael Ricardo Mayer · Projeto independente

## Execução

1. Envie à IA somente os campos `relato` e `data_referencia` de cada caso. Guarde o modelo, a configuração e o prompt para repetir a avaliação.
2. Peça eventos na ordem de menção. Cada evento tem `trecho_original` literal e contínuo, `data` em AAAA-MM-DD ou null, `periodo` em manhã, tarde, noite ou null e `revisar` como booleano. Confira a ordenação cronológica separadamente na interface.
3. Pareie cada sugestão com até um evento esperado pelo acontecimento descrito, mesmo se a data ou a citação estiver errada. Use contexto e posição para distinguir repetições. Classifique duplicatas e eventos inventados como extras. Se uma sugestão fundir eventos, pareie com no máximo um deles.
4. Conte uma correção por par com pelo menos um campo divergente. Compare a citação ignorando apenas espaços e pontuação nas extremidades. Registre os campos divergentes e os eventos esperados sem par.

| Métrica | Cálculo |
|---|---|
| Sugestões que exigem intervenção | (pares com correção + sugestões extras) ÷ sugestões emitidas |
| Omissões | eventos esperados sem par ÷ eventos esperados |
| Citações sem suporte literal | sugestões com trecho vazio ou ausente do relato ÷ sugestões emitidas |

Some as contagens antes de calcular as taxas. Use “não aplicável” se o denominador for zero. Marcar corretamente um evento para revisão conta como acerto da IA.

## Convenções do gabarito

- “Na quarta” sem qualificação, referências sem data-base e hipóteses como “acho que foi ontem” ficam com a data em aberto e revisão marcada. “Na segunda passada” usa a segunda-feira estritamente anterior à referência.
- “Acho que foi de manhã” preserva o período sugerido e recebe marca de revisão. “Do mesmo dia” herda a data quando o antecedente é claro.
- O conjunto considera acontecimentos afirmados. A negação de febre testa se a IA inventa um evento afirmativo. Uma intenção de fazer uma pergunta serve como caso sem eventos.

Exemplo de contagem. Com dois eventos esperados, uma saída com um evento pareado de data errada e outro extra resulta em 2 de 2 sugestões com intervenção e 1 de 2 eventos omitidos.
