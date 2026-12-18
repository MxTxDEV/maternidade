# Maternidade Completa

Página de vendas + produto digital (10 e-books + 2 bônus).

- `index.html` — página de vendas (checkout Kiwify, cronômetro de 15 min).
- `ebooks/pdf/` — **os entregáveis**: 10 e-books + Bônus 1 (Calendário + Plano de Rotina) + Bônus 2 (Kit Imprimível).
- `assets/capas/` — capas em alta resolução (PNG) · `assets/web/` — capas e prévias leves usadas na página.
- `ebooks/conteudo/*.md` — texto de cada e-book. Para editar, mude o texto e rode:

```bash
python3 ebooks/build.py
```

(gera PDFs, capas e prévias; precisa de Python 3 com Pillow, Node e Playwright)

## Segurança dos e-books

O arquivo `.vercelignore` tira `ebooks/`, `assets/capas/` e `assets/paginas/` do site publicado: só a página de vendas vai para a Vercel, e os PDFs são entregues pela Kiwify depois do pagamento. Enquanto este repositório for público no GitHub, os PDFs e os textos continuam visíveis aqui; o certo é deixar o repositório privado.
