# AI vijeće – lokalni pilot

## Priprema za Windows
1. Instalirajte Git, Node.js LTS (22.12 ili noviji) i uv prema službenim uputama: https://git-scm.com/download/win, https://nodejs.org/, https://docs.astral.sh/uv/getting-started/installation/.
2. U PowerShellu: `git clone -b council-v1 https://github.com/imesarov/llm-council.git`.
3. Otvorite mapu llm-council i pokrenite Pokreni-Windows.cmd.
4. Pri prvom pokretanju u otvorenoj .env datoteci unesite vlastiti ključ iz https://openrouter.ai/settings/keys. Spremite, zatvorite i ponovno pokrenite skriptu.
5. Kad se pokrenu backend i frontend, otvorite http://localhost:5173. Za zaustavljanje zatvorite oba serverska prozora.

## Test
Koristite izmišljene podatke i jednostavno pitanje. Provjerite tri neovisna odgovora, evaluacije i završnu sintezu. Po potrebi provjerite dostupnost identifikatora modela na OpenRouteru i promijenite COUNCIL_MODELS i CHAIRMAN_MODEL u .env. Postavite limit potrošnje ključa na OpenRouteru; MAX_OUTPUT_TOKENS ograničava izlaz po pozivu, ne ukupnu potrošnju. Jedna rasprava može pokrenuti osam API poziva.

## Ograničenja i sigurnost
Repozitorij je javan. Ne objavljujte .env, poslovnu memoriju, osobne ili zdravstvene podatke. Lokalno spremljena povijest nije šifrirana. Upiti i odgovori šalju se OpenRouteru i pružateljima modela; ovo nije lokalno izvođenje modela. Nema autentikacije; ne izlažite portove mreži. Pilot zadržava izvorni način rada: jedan upit po razgovoru. Zajednička memorija, višekružni razgovor, detaljno praćenje troškova i produkcijska sigurnost nisu implementirani. Modeli nemaju pristup memoriji postojećih ChatGPT/Claude računa. Potrebno je testirati instalaciju i stvarne API odgovore prije uporabe.
