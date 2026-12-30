-- Budget et réservations. À exécuter dans l'éditeur SQL de Supabase.
create table budget (
  id int primary key check (id = 1),
  plafond numeric not null check (plafond >= 0)
);
create table reservations (
  id uuid primary key default gen_random_uuid(),
  travail text unique,
  montant numeric not null check (montant >= 0),
  creee_le timestamptz not null default now()
);
insert into budget values (1, 2.00);

alter table budget enable row level security;
alter table reservations enable row level security;

-- Le verrou sur la ligne du budget traite les demandes une par une.
create function reserver_budget(p_montant numeric) returns uuid
language plpgsql set search_path = public as $$
declare v_plafond numeric; v_utilise numeric; v_id uuid;
begin
  if p_montant is null or p_montant <= 0 then raise exception 'Montant incorrect'; end if;
  select plafond into v_plafond from budget where id = 1 for update;
  select coalesce(sum(montant), 0) into v_utilise from reservations;
  if v_utilise + p_montant > v_plafond then return null; end if;
  insert into reservations (montant) values (p_montant) returning id into v_id;
  return v_id;
end $$;

create function lier_travail(p_reservation uuid, p_travail text) returns void
language sql set search_path = public as $$
  update reservations set travail = p_travail where id = p_reservation;
$$;

create function solder_travail(p_travail text, p_cout numeric) returns void
language sql set search_path = public as $$
  update reservations set montant = greatest(p_cout, 0) where travail = p_travail;
$$;

create function liberer_reservation(p_reservation uuid) returns void
language sql set search_path = public as $$
  delete from reservations where id = p_reservation and travail is null;
$$;

-- Seul le serveur peut appeler ces fonctions.
revoke execute on function reserver_budget(numeric), lier_travail(uuid, text), solder_travail(text, numeric), liberer_reservation(uuid) from public, anon, authenticated;
grant execute on function reserver_budget(numeric), lier_travail(uuid, text), solder_travail(text, numeric), liberer_reservation(uuid) to service_role;
grant select, insert, update, delete on budget, reservations to service_role;
revoke all on budget, reservations from anon, authenticated;
