# Súkromie a hranice exportu

Tento repozitár je **verejný, metodický skill**. Obsahuje len poznatky,
ktoré platí pre každého bádateľa na Slovensku:

- kde sú uložené matriky, súpisy a urbáre a aké platia právne limity,
- ako sa číta rukopis (paleografia, HTR pravidlá),
- aké online databázy existujú a ako ich technicky použiť,
- historické fakty (SNP, poľovnícke/Jáchymovské náborové kampane 1945–55).

## Čo sa sem nikdy nedostane

- profily, matričné karty, JSON výťažky ani skeny konkrétnych osôb,
- zoznamy cieľových priezvisk, rodinné stromy, hypotézy o pôvode rodiny,
- údaje o žijúcich osobách alebo záznamoch mladších ako 100 rokov,
- heslá, cookies, tokeny, API kľúče, domáce cesty a e-maily súkromných osôb.

Inštitucionálne kontakty archívov (napr. `archiv.bb@minv.sk`) sú verejné
a povolené. Príklady v skille sú fiktívne (Novák, Kováč).

## Ako to bolo zostavené

Skill vznikol selektívnou extrakciou z súkromného výskumného projektu:
skopírovali sa len generické referencie a skripty, potom sa odstránili
všetky rodinné ukotvenia (mená, priezviská, frame-ID, konkrétne prípady)
a nahradili fiktívnymi príkladmi. Pred prvým pushom sa export skontroloval
lokálnym denylistom odvodeným z súkromných profilov projektu — denylist
sám sa **do exportu nezahŕňa** (ináč by zverejnil, čo sa skrývalo).
Po každej zmene spúšťajte `scripts/check_no_personal_data.py`.

## Pravidlo pre prispievateľov

Ak pridávate príklad, použite fiktívne meno a obec, alebo historickú
osobnosť s verejným významom. Ak nie ste istí, príklad vynechajte.
