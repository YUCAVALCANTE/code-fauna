-- =====================================================================
-- Code Fauna · Freio da tabela de métricas (eventos)
-- Pode rodar mais de uma vez. Não muda nem apaga nenhum dado existente.
--
-- Por quê: qualquer visitante pode gravar um evento anônimo (é assim que as métricas funcionam sem conta).
-- Sem limite, um robô poderia encher o banco, e com o banco cheio ninguém salva progresso.
--   1. A hora do evento passa a ser sempre a do servidor.
--   2. Passando de 20 mil eventos em 24 horas, os seguintes são descartados em silêncio: o jogo segue
--      normal, só a métrica daquele período fica de fora. Uso normal hoje: dezenas por dia.
--      A Saúde da coleção avisa antes, a partir de 15 mil (ferramentas/saude.py).
--   3. Função nova no banco nasce fechada: quem precisar dela recebe a permissão explicitamente.
-- =====================================================================
create or replace function public.eventos_freio()
returns trigger language plpgsql volatile security definer set search_path = '' as $$
begin
  new.criado := now();
  -- o limit evita contar além do teto; usa o índice eventos_criado
  if (select count(*) from (select 1 from public.eventos where criado > now() - interval '24 hours' limit 20000) x) >= 20000 then
    return null;
  end if;
  return new;
end;
$$;
revoke all on function public.eventos_freio() from public, anon, authenticated;
drop trigger if exists eventos_freio on public.eventos;
create trigger eventos_freio before insert on public.eventos for each row execute function public.eventos_freio();

-- Só vale para funções criadas daqui para a frente; as que já existem continuam com as permissões que têm.
alter default privileges in schema public revoke execute on functions from anon, authenticated;
alter default privileges revoke execute on functions from public;

-- Conferência: tem de devolver uma linha, eventos_freio | O
select tgname, tgenabled from pg_trigger where tgrelid = 'public.eventos'::regclass and not tgisinternal;
