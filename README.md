# Startup Graveyard Brasil

**EN — What remains when a startup shuts down.** A community-maintained, source-linked
archive of Brazilian startup shutdowns and discontinued technology operations, with
documented causes and lessons for the entrepreneurial ecosystem. Open data (JSON/CSV),
methodology and contribution guide in this repository; contributions and
evidence-based corrections are welcome. Status: active, launched December 2026.
License: MIT (see `LICENSE`). Full documentation below, in Portuguese.

**PT — O que fica quando uma startup fecha.** Acervo comunitário, com fontes, de
encerramentos de startups brasileiras. Documentação completa abaixo.

---

**O que fica quando uma startup fecha.**

Um acervo comunitário de encerramentos de startups e operações tecnológicas no Brasil. Inspirado na ideia histórica do Dot-Com Graveyard, o projeto pretende combater o viés de sobrevivência e preservar aprendizados do ecossistema empreendedor.

**47 registros iniciais · 2000–2026 · fontes públicas**

## Cemitério de startups brasileiras: casos, motivos e dados abertos

Consulte histórias de encerramentos, post-mortems e operações descontinuadas no Brasil. O acervo é voltado a fundadores, investidores, pesquisadores e contribuidores de código aberto.

## Explore o acervo

**[Abra o portal público](https://kallebyx.github.io/startup-graveyard-brasil/)** · [Discussão de lançamento](https://github.com/KallebyX/startup-graveyard-brasil/discussions/1)

- [Casos completos em HTML, com links permanentes](https://kallebyx.github.io/startup-graveyard-brasil/casos.html)
- [FAQ, metodologia e como citar](https://kallebyx.github.io/startup-graveyard-brasil/dados.html)
- [Índice legível por IA (llms.txt)](https://kallebyx.github.io/startup-graveyard-brasil/llms.txt)
- [Base em JSON](data/startups.json) — para pesquisa, análise e automação.
- [Base em CSV](data/startups.csv) — para planilhas e visualização.
- [Metodologia](METHODOLOGY.md) — critérios, limitações e classificação.
- [Como contribuir](CONTRIBUTING.md) — envie novos casos e correções.
- [Abra uma issue](https://github.com/KallebyX/startup-graveyard-brasil/issues/new/choose) para sugerir um caso ou contestar um registro.

O Distrito identificou 8.258 encerramentos entre janeiro de 2015 e setembro de 2024, conforme [levantamento divulgado pelo InfoMoney](https://www.infomoney.com.br/business/brasil-viu-mais-de-8-mil-startups-deixarem-de-existir-na-ultima-decada/). A lista nominal completa não está disponível nessa reportagem. Nosso catálogo inicial não representa todas essas empresas.

## Execute localmente

Sem dependências e sem chave de API:

```sh
git clone https://github.com/KallebyX/startup-graveyard-brasil.git
cd startup-graveyard-brasil
python3 -m http.server 8000
```

Abra http://localhost:8000. A interface permite busca, filtros, detalhes e exportação CSV. Para validar e regenerar os formatos:

```sh
python3 scripts/validate.py
```

## Como ajudar

[Primeira tarefa para voluntários](https://github.com/KallebyX/startup-graveyard-brasil/issues/2) · [Comunidade](https://github.com/KallebyX/startup-graveyard-brasil/discussions/1). Não é necessário programar: contribua com uma fonte pública, uma correção ou um relato documentado.

1. Procure por uma startup encerrada que ainda não esteja no acervo.
2. Localize anúncio oficial, relato do fundador, decisão judicial ou reportagem confiável.
3. Abra uma issue ou pull request com o evento e a fonte. Não atribua causas sem evidência.
4. Compartilhe o projeto com pesquisadores, fundadores e comunidades.

## Roadmap

- Ampliar o acervo por região, setor e período, incluindo startups pouco conhecidas.
- Registrar múltiplas evidências por caso e níveis explícitos de confiança.
- Revisar registros históricos e criar um fluxo editorial contínuo.
- Publicar análises agregadas das causas sem confundir a amostra com todo o Brasil.

## Licença

Código e conteúdo editorial original: MIT. O projeto não reivindica direitos sobre artigos, marcas, logotipos ou materiais de terceiros; as fontes são referenciadas e permanecem sujeitas aos seus próprios direitos.

**Nota editorial:** encerramento não significa necessariamente falência, má gestão ou insucesso pessoal. Empresas adquiridas, produtos descontinuados, saídas do Brasil e falências têm rótulos distintos. Conhecimento está sujeito a revisão.

---

English: A community-maintained, source-linked archive of Brazilian startup shutdowns and discontinued technology operations. Contributions and evidence-based corrections are welcome.
