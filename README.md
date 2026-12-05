# Parque Rodopio – ingressos online

Site em **Django** para vender ingressos de 10 atrações. Ao clicar numa atração abre a foto, os detalhes e o botão de compra.
Banco de dados: **Supabase (Postgres)**. Hospedagem: **Vercel**. Versionamento: **Git/GitHub**.

## 1. Rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # sem DATABASE_URL usa SQLite local
python manage.py migrate
python manage.py seed_attractions  # cria as 10 atrações
python manage.py createsuperuser
python manage.py runserver
```

Site: http://127.0.0.1:8000 · Admin: http://127.0.0.1:8000/admin

## 2. Supabase (banco)

1. Crie um projeto em supabase.com.
2. Em **Project Settings > Database > Connection string**, copie a URL do **Transaction pooler** (porta 6543).
3. Coloque no `.env` como `DATABASE_URL=...` (troque `[YOUR-PASSWORD]` pela senha).
4. Rode `python manage.py migrate` e `python manage.py seed_attractions` **do seu computador** para criar as tabelas no Supabase.

### Fotos reais (opcional)
Envie as fotos em **Supabase > Storage** (bucket público), copie a URL e cole no campo **URL da foto** da atração no `/admin`. Sem URL, o site usa as ilustrações em `tickets/static/tickets/img/`.

## 3. Git e GitHub

```bash
git init
git add .
git commit -m "Primeiro commit"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/parque-rodopio.git
git push -u origin main
```

## 4. Deploy na Vercel

1. Em vercel.com: **Add New > Project** e importe o repositório do GitHub.
2. Em **Environment Variables**, cadastre:
   - `SECRET_KEY` (uma chave longa e aleatória)
   - `DEBUG` = `False`
   - `DATABASE_URL` (a do Supabase)
   - `ALLOWED_HOSTS` = `.vercel.app` (e seu domínio próprio, se houver)
   - `CSRF_TRUSTED_ORIGINS` = `https://*.vercel.app` (e `https://seudominio.com.br`)
3. Clique em **Deploy**. O `vercel.json` e o `build_files.sh` já cuidam do resto (inclusive `collectstatic`).

## Estrutura

```
config/            settings, urls, wsgi (expõe `app` para a Vercel)
tickets/           models, views, carrinho, templates, static
  management/commands/seed_attractions.py
scripts/gerar_imagens.py   gera as 10 ilustrações SVG
vercel.json  build_files.sh  requirements.txt  .env.example
```

## Próximos passos sugeridos
- Pagamento real (Pix / Mercado Pago / Stripe) no lugar do pagamento simulado em `tickets/views.py › checkout`.
- Envio do ingresso por e-mail com QR Code.
- Controle de lotação por data.
