# profile-github

Banner hero do GitHub Profile README (repo `luizfelipemello/luizfelipemello`).

## Stack
- SVG puro com animações SMIL (sem JS — restrição do GitHub, que serve imagens via proxy camo com CSP estrito).
- `dark.svg` e `light.svg` são **gerados** — nunca editar à mão.

## Como editar
Fonte única: o template + paletas vivem em `gen.py`. Fluxo:
1. Editar textos/cores/layout em `gen.py` (ASCII_LINES, PHRASES, info_block, pills, paletas DARK/LIGHT).
2. `python3 gen.py` — regenera os dois SVGs pixel-identical, só mudando a paleta.
3. Validar: `xmllint --noout dark.svg light.svg`.

## Restrições do GitHub (não-óbvias)
- `:hover`/CSS/JS não funcionam em SVG embutido via `<img>` — só SMIL.
- Troca dark/light é feita pelo `<picture>` no README, não dentro do SVG.
- Links dentro do SVG não são clicáveis via `<img>`; links reais ficam nos badges do README.
