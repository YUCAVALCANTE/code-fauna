# Segurança da Code Fauna

Guia curto do que protege os jogos e do que o CI confere. Vale para todos os repositórios.

## Por que é simples

Os jogos são sites estáticos no GitHub Pages. Não há servidor nosso, senha, pagamento nem upload.
O único dado de pessoas fica no Supabase (projeto `mssudkzjvzbbdnlwnxso`): progresso de quem
entrou com Google, GitHub ou Microsoft, certificados e eventos anônimos de uso. Quase todo o risco está em
três lugares: a chave do banco, as regras do banco (RLS) e o texto que aparece na tela.

## Regras

1. **Chaves.** No código só entra a chave publicável (`sb_publishable_...`), que é feita para
   ficar no navegador. A `service_role` (ou `sb_secret_...`), tokens do GitHub e senhas de banco
   nunca entram em nenhum repositório. Se uma vazar, troque a chave no painel do Supabase na hora:
   apagar o commit não basta, porque o histórico já foi publicado.
2. **Banco.** Toda tabela nova precisa de:
   - `alter table public.X enable row level security;`
   - políticas que comparam `auth.uid() = user_id` (ler, criar, atualizar e apagar só o que é seu);
   - `grant select, insert, update, delete on public.X to authenticated;` (o projeto não dá
     permissão automática a tabela nova). Nada de update, delete ou all para `anon`.
   - Funções `security definer` com `set search_path = ''` e `revoke all ... from public, anon`
     quando forem só para quem entrou.
   - Tabela em que visitante sem conta pode gravar (hoje só `eventos`) precisa de teto de gravação:
     `supabase/protecao-eventos.sql`. O que sai dela é texto de fora: nunca vai cru para issue, log ou tela.
3. **Certificados.** Só a função `emitir_certificado` grava em `certificados`; ela confere o
   progresso salvo no banco e o tempo mínimo, pelo relógio do servidor (decisão 0055). Ninguém tem
   insert ou update em `certificados` nem em `certificado_relogio`. Limite conhecido: o progresso é
   gravado pelo navegador, então quem souber mexer e esperar o tempo passar consegue forjar a conclusão.
   Curso com prova (decisão 0056) também exige a prova aprovada. `certificado_perguntas` e `certificado_provas`
   têm o gabarito: nunca dar `grant` nelas nem publicar as perguntas.
4. **Texto na tela (XSS).** Nome da conta, nome do certificado, código e respostas digitadas entram
   por `textContent`, pelo `h()` dos jogos (que cria nós de texto) ou passam por `esc()` antes de
   `innerHTML`. Nunca montar HTML com texto que veio do usuário ou da URL sem escapar.
5. **CSP.** Toda página publicada tem `<meta http-equiv="Content-Security-Policy">`. Base:

   ```
   default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline';
   img-src 'self' data: https://*.goatcounter.com; font-src 'self';
   connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com;
   object-src 'none'; base-uri 'self'; form-action 'none'
   ```

   Script em linha entra pelo hash (`'sha256-...'`), calculado pelo gerador quando o HTML é gerado.
   `'unsafe-inline'` em `script-src` só vale numa página isolada que roda o código da pessoa (iframe com
   `sandbox` sem `allow-same-origin` e `default-src 'none'`; modelos: `previa.html` do Silk.web e do Armadillo.ts).
   CDN nunca entra inteira em `script-src`: sirva do próprio site. Worker que baixa o Pyodide não precisa dela na página.
   Todos os jogos e o site dividem o mesmo endereço e a mesma conta: uma página sem CSP enfraquece todas.
   WebAssembly usa `'wasm-unsafe-eval'`; `'unsafe-eval'` não é aceito. Ao mudar a CSP, abra a
   página e confira no console que não aparece "Refused to ..." / "violates the following
   Content Security Policy".
6. **Login.** Redirect URLs do Supabase só com `https://yucavalcante.com/<repo>/**`. Provedores
   ligados: Google, GitHub e Microsoft (e-mail desligado). No aplicativo da Microsoft, a declaração opcional
   `xms_edov` confirma que o e-mail da conta foi verificado. O segredo dela vence em dezembro de 2028.
7. **GitHub.** Secret scanning, push protection e Dependabot alerts ligados na conta
   (Settings → Code security). Cada repositório tem `.github/dependabot.yml` para as ações do CI.
   Workflows com `permissions:` mínimas e sem `pull_request_target`; ação de terceiros só pelo código
   completo do commit, conferido no repositório original.

## O que o CI confere

- **Em todo PR de todo jogo:** `.github/workflows/seguranca.yml` chama
  `seguranca-comum.yml` deste repositório, que roda `ferramentas/seguranca.py`. Ele barra o PR
  com chave secreta, tabela sem RLS ou sem política, grant perigoso para `anon`, política de
  update/delete com `using (true)`, página sem CSP, CSP com `'unsafe-eval'` ou script em linha
  cujo hash não está na CSP (o navegador bloquearia). Também barra script em linha liberado, CDN inteira
  liberada e workflow perigoso. O próprio verificador é testado por `testes/seguranca_teste.py`.
  Rodar local: `python3 ferramentas/seguranca.py ../<repo>`.
- **Duas vezes por dia:** a "Saúde da coleção" (`ferramentas/saude.py`) tenta ler todas as
  tabelas de progresso, `certificados` e `eventos` como visitante anônimo, gravar um certificado
  e emitir um sem login. Se qualquer uma dessas coisas funcionar, a checagem falha e avisa na issue
  de status.
