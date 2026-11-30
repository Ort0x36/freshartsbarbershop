# Site da Fresh Arts Barbershop (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- Página: `assets-src/index.src.html`. Tabela de serviços: lista `SERVICOS` em `assets-src/build.py` (gera a tabela e o JSON do agendamento).
- Logo em vetor: `assets-src/logo.py` (curvas da Sedgwick Ave Display, OFL, em `fontes-logo/`).
- WhatsApp: `WHATSAPP_NUMBER` no começo do `<script>` (vazio na prévia; o Google mostra +353 83 090 7187, que vira `353830907187`).
- Horário normal (`SEMANA`) e de Natal (`FESTA`, até 05/01/2027) no `<script>`. Teste: `?dia=2026-12-24&hora=16:30`.
- Fotos (`img/`): posts do Instagram @freshartsbarbershop (19/07 a 10/11/2026). Nenhuma foto com criança.
