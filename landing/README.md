# Landing page do cartão NFC

Página estática (HTML + CSS + JS puro, sem build): foto, nome/cargo, botão **WhatsApp**, botão **Salvar contato** (.vcf) e **redes sociais**.

## Como personalizar
1. Edite `config.js` (nome, cargo, WhatsApp com DDI+DDD, e-mail, redes, cores).
2. Coloque sua foto como `foto.jpg` (quadrada, até ~300 KB) e, opcional, um `banner.jpg` (~1200x400) nesta pasta. Sem eles, aparecem as iniciais e o gradiente.
3. Gere o contato: `python3 gerar-vcf.py` (recria `contato.vcf` com seus dados e a foto).
4. Publique a pasta `landing/` e grave a URL na tag.

Layout do design system Inceptum (tema escuro, fontes Instrument Serif/Sans e Space Mono hospedadas em `fonts/`). `brand` muda a marca do topo e do rodapé; `available:false` esconde o ponto verde; sem `banner.jpg` aparece só o glow com circuitos.

Redes suportadas em `type`: instagram, linkedin, github, youtube, facebook, x, tiktok, website, email.

## Testar local
`python3 -m http.server 8080 --directory landing` e abra `http://localhost:8080`.

## Publicar (HTTPS é obrigatório para o botão de contato funcionar bem no iPhone)
- **GitHub Pages / Vercel / Netlify / Cloudflare Pages**: aponte para a pasta `landing/`.
- **VPS (nginx)**: sirva a pasta; garanta `.vcf` com `Content-Type: text/vcard` (o nginx padrão já faz isso).

## Gravar na tag (NFC Tools)
Escrever → Adicionar registro → **URL/URI** → `https://seudominio.com/` → Escrever.
Use tag **NTAG213/215/216**. Use URL curta e fixa: o conteúdo muda editando a página, sem regravar a tag.
