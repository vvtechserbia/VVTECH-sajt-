# STRELICA — brzi FPV dron sa lansirne rampe

Parametarski projekat nosača (airframe) za kompaktnu letelicu velike brzine, oblika metka, koja
poleće sa repa (tail-sitter) sa šine, i lansirne rampe uz njega. **Ceo nosač je 3D štampa — nema
ni jedne aluminijumske cevi.** Sve je modelovano u CadQuery-ju, štampa se na **QIDI Q2C**, a
komponente se kupuju u Srbiji.

Dve varijante iz istog fajla:

* **Strelica-K** — sa nosećim krilom raspona 500 mm i elevonima, na **Pixhawk 6C Mini**
  sa ArduPlane QuadPlane. ~1105 g, procena **238 km/h** sa elisama 5×4,8 i **319 km/h** sa 5×6,5.
* **Strelica-Q** — bez krila, samo stabilizatori na repu, Betaflight stek 30,5 mm.
  ~870 g, ~148 km/h.

**Interaktivni 3D pregled sa celom dokumentacijom:**
https://claude.ai/artifact/7Zc3BeLYy3vtdUQZFRBSC4

![Strelica](slike/dron_izo.png)

---

## Namena i granice projekta

Ovo je **civilni** trkački/istraživački dron. Nosivost mu je FPV kamera i telemetrija.

Projekat **ne sadrži i neće sadržati**: bojevu glavu, eksploziv ili bilo kakav ubojni teret,
upaljač, sistem za traženje/prepoznavanje/praćenje cilja, automatsko navođenje u sudar, niti
presretanje drugih vazduhoplova. Namerno udaranje u drugi vazduhoplov nije deo ovog dizajna.

Ako bi se isti nosač razvijao kao **vojna oprema**, to u Srbiji potpada pod Zakon o proizvodnji i
prometu naoružanja i vojne opreme — traži dozvolu Ministarstva odbrane i upis u registar
proizvođača. To je pravni, a ne tehnički put.

---

## Brzi pregled

| Veličina | Strelica-K (sa krilom) | Strelica-Q (bez krila) |
|---|---|---|
| Dužina (sa stabilizatorima) | 374 mm | 374 mm |
| Dijagonala motora | 230 mm | 230 mm |
| **Raspon krila** | **500 mm** | — |
| Tetiva / površina krila | 90 mm / 4,50 dm² | — |
| Raspon stabilizatora na repu | 140 mm | 140 mm |
| Prečnik trupa | 72 mm | 72 mm |
| Raspon preko elisa | 357 mm | 357 mm |
| Elise | 5″ (127 mm), potisne, trokrake | isto |
| Masa štampanih delova | **543 g** (siva ASA) | ~356 g |
| Poletna masa (6S 1300) | **~1105 g** (sa Pixhawk-om) | ~870 g |
| Težište | 158 mm od dna repa | 164 mm |
| Neutralna tačka / rezerva | −65 mm / **26 % tetive** | CP rezerva 0,31 kalibra |
| Otpor na 162 km/h | **4,22 N** | 6,78 N |
| Ekvivalentna ravna ploča | 33,9 cm² | 25,2 cm² |
| **Procena max brzine** | **238 km/h** (5×4,8) / **319 km/h** (5×6,5) | **148 km/h** |
| Najbolja finesa | 7,0 na 70 km/h | — |
| Brzina prevlačenja | 70 km/h | — |
| Autonomija (6S 1300) | ~17–21 min | ~3,5 min |
| Kontroler leta | **Pixhawk 6C Mini** na štampanom nosaču | Betaflight stek 30,5 mm |
| Upravljački softver | **ArduPlane 4.5+ QuadPlane** (tailsitter) | Betaflight |
| Opterećenje krila | 246 g/dm² | — |
| Rampa | 2020 profil 800 mm ili DIN šina TS35, uglovi 0/45/60/75/90° | isto |
| Materijal za štampu | siva ASA (Nature3D) — svi delovi | isto |

Prekidači su u `cad/strelica.py`: `WING = True` / `WING = False` za krilo i
`FC = "pixhawk"` / `FC = "stack"` za kontroler leta.

Provere su programske (`python cad/strelica.py --check`): sudari delova, zazori elisa prema svim
delovima i prema rampi, visina elisa iznad tla po uglu rampe, staje li svaki deo na ploču
štampača, masa i težište. Rezultati su u [`izvestaj.json`](izvestaj.json).

---

## Fajlovi

```
strelica-dron/
├── cad/strelica.py      parametarski model (sve mere na jednom mestu)
├── stl/                 26 delova, već okrenutih za štampu (uklj. 2 kalupa za antene)
├── step/                STEP po delu + sklopovi — *ne ide u git* (49 MB), pravi ga skripta
├── slike/               renderi
├── pregled/index.html   interaktivni 3D pregled (isti kao link gore)
└── izvestaj.json        mase, težište, sudari, zazori, provera štampača
```

Pokretanje:

```bash
pip install cadquery
cd cad
python strelica.py            # STL u ../stl, STEP u ../step, izveštaj u ../izvestaj.json
python strelica.py --check    # samo provere, bez izvoza
```

Izveštaj sadrži i **budžet otpora po komponentama**, **neutralnu tačku** i
**procenu brzine** (`ucinak`, `ucinak_5x6.5`, `ucinak_bez_krila`).

---

## Štampani delovi (QIDI Q2C, 270×270×256 mm)

Svi delovi staju **ravno** i nijedan ne traži podršku u datoj orijentaciji.
Dizna 0,4 mm, sloj 0,2 mm (0,16 za nos i ploču konektora), 4 perimetra, 5 gornjih/donjih slojeva.

| Deo | Kom | Materijal | Ispuna | Orijentacija | Masa |
|---|---|---|---|---|---|
| `glavcina` | 1 | ASA | 25 % | donji čep na ploči, brim | 71 g |
| `trup_gornji` | 1 | ASA | 22 % | uspravno | 27 g |
| `trup_donji` | 1 | ASA | 22 % | uspravno | 45 g |
| `nos_kamera25` ili `nos_kamera40` | 1 | ASA | 20 % | osnovom na ploči | 46 g |
| `rep` (sa 4 stabilizatora) | 1 | ASA | 20 % | suknjom na ploči, **brim 5 mm** | 69 g |
| `krak` | 4 | ASA | 30 % | **izlaznom ivicom i motorskom ravni na ploči** | 4× 34 g |
| `krilo` | 2 | ASA | 12 % | **ravnim dnom na ploči** (215×90 mm) | 2× 47 g |
| `elevon` | 2 | ASA | 30 % | ravnom stranom na ploči | 2× 8 g |
| `ramenjaca` | 1 | ASA | 100 % | ležeći (180 mm) | 14 g |
| `kapak_servo` (blister) | 2 | ASA | 60 % | prirubnicom na ploči | 2× 2 g |
| `nosac_fc` (nosač Pixhawk-a) | 1 | ASA | 35 % | **stojeći na stopi**, brim | 12 g |
| `nosac_antene` | 1 | ASA | 40 % | ravno | 2 g |
| `ploca_konektora` | 1 | ASA | 60 % | ravno, čep nagore | 3 g |
| `kapica_porta` | 1 | TPU 95A ili ASA | 40 % | ravno | 2 g |
| `klizac_A`, `klizac_B` | 1+1 | ASA | 100 % | glavom na ploči | 3 g |
| `klizac_din_A`, `klizac_din_B` | 1+1 | ASA | 100 % | na boku | 8 g |
| `kalup_antene_58` | 1 | ASA ili PLA | 20 % | ravno | alat |
| `kalup_antene_24` | 1 | ASA ili PLA | 20 % | ravno, brim (Ø 96 mm) | alat |
| `rampa_zglob` | 1 | ASA | 40 % | ravno | — |
| `rampa_stopa` | 1 | ASA | 40 % | bokom na ploči | — |
| `rampa_granicnik` | 1 | ASA | 40 % | sedlom uspravno | — |
| `rampa_granicnik_din` | 1 | ASA | 40 % | kandžama na ploči, **sa brim-om** | — |
| `rampa_kapa_profila` | 3 | ASA | 25 % | ravno | — |

Ukupno **543 g** ASA za celu Strelicu-K (bez delova rampe), oko **356 g** za
Strelicu-Q (bez krila, elevona, ramenjače, kapaka — i bez `nosac_fc`, jer
Strelica-Q ostaje na Betaflight steku).

Za Strelicu-Q se ne štampaju `krilo`, `elevon`, `ramenjaca`, `kapak_servo` —
`WING = False` u `cad/strelica.py`.

### Dve orijentacije koje su bile prava odluka

**Krak** se štampa tako da **izlazna ivica profila leži na podlozi**. Zato je
profil pomeren da mu izlazna ivica padne tačno u motorsku ravan (`w = NAC_W0`),
pa krak i gondola stoje u istoj ravni: ravan prvi sloj od ~700 mm², a sve
ostale površine kraka su gotovo uspravni zidovi. **Nijedna podrška.**

**Krilo** ima **ravno dno** i leži njime na podlozi; gornjaka je kupola najvećeg
nagiba ~20°. Zato je blister servo ležišta izdvojen u zaseban deo
(`kapak_servo`) — da ravno dno ostane ravno. **Nijedna podrška.**

Štampaju se **ili** klizači za 2020 **ili** klizači za DIN šinu (isti M3 umetak u trupu), i
odgovarajući graničnik.

| Materijal | Dizna | Ploča | Napomena |
|---|---|---|---|
| ASA (siva, Nature3D) | 250–260 °C | 100–110 °C | hlađenje 0–20 %, brzina 40–50 mm/s |
| ASA — prvi sloj | 260 °C | 110 °C | hlađenje 0 %, 20 mm/s, protok 105 % |
| TPU 95A (opciono) | 225–235 °C | 50 °C | samo `kapica_porta`; može i iz ASA |

### ASA na Q2C — šta mora

Q2C ima **zatvoreno kućište, ali bez grejača komore** (ploča do 120 °C, dizna do 370 °C, ASA je na
spisku podržanih materijala). ASA se uvija ako komora nije topla, pa:

* vrata i gornji poklopac **zatvoreni celo vreme**, i bar 15 min pre štampe grej ploču na 110 °C
  da se komora zasiti toplotom;
* hlađenje **0 % na prvom sloju, 10–20 % posle** — više od toga odvaja slojeve;
* **brim 5 mm** na svim delovima širim od 80 mm: `rep` (101×101×78 mm sa stabilizatorima),
  `glavcina`, `krilo` (215×90 mm — dugačko i tanko, uglovi se prvi odlepe),
  `kalup_antene_24` (Ø 96 mm);
* ploču obrisati izopropanolom; po potrebi tanak sloj lepka u stiku;
* štampač dalje od vrata, prozora i promaje — jedan nalet hladnog vazduha odlepi ugao.

ASA je UV-postojana i ne omekšava u vrelom autu (Tg ~105 °C), pa je za letelicu koja stoji na suncu
bolja od PETG-a. **PLA ne koristiti.** Ventilacija: ASA ispušta stiren — štampati u prozračenoj
prostoriji ili sa filterom.

---

## Kupovina — sve iz Srbije (provereno 7. 12. 2026.)

Tražio si da **sve komponente mogu da se kupe u Srbiji**. Prvo šta je nađeno i
provereno, pa onda šta nije — bez zaobilaženja.

### Može li baš sve da se kupi u Srbiji? — provereno 7. 12. 2026.

Kratak odgovor: **da, ali FPV pogon ne postoji ni na jednom srpskom veb-šopu sa
objavljenom cenom.** Postoji u Srbiji — u prodavnici u Novom Sadu i na
KupujemProdajem — samo se ne naručuje klikom. Sve ostalo ima srpski veb-šop sa
cenom u dinarima.

| grupa | može u Srbiji? | gde |
|---|---|---|
| Konektori (XT60, ugradni XT60, JST-XH 7-pin) | **da, veb-šop** | elektromodul.rs, mikroprinc.com |
| u.FL/IPEX kablovi i PCB antene 2,4 GHz | **da, veb-šop** | elektromodul.rs |
| GNSS modul (Neo-M8N / Waveshare L76K) | **da, veb-šop** | elektromodul.rs, malina314.com |
| Keramička GNSS antena 28×28, u.FL | **da** | KupujemProdajem (provereni oglas) |
| Servo MG90S / SG90 | **da, veb-šop** | elektromodul.rs |
| Bakarna traka, buck 5 V, kondenzator | **da, veb-šop** | elektromodul.rs, mikroprinc.com |
| **Mesingani umetci M3** | **da, veb-šop** | elektromodul.rs, aldorshop.rs |
| Alat za utiskivanje umetaka | **da, veb-šop** | elektromodul.rs |
| ASA siva 1,75 mm, 1 kg | **da, veb-šop** | aldorshop.rs (Spectrum ASA 275 tamno siva), KP |
| Vijci M2 / M2,5 / M3, profil 2020, T-matice | **da** | šrafovska roba, KP |
| **Motori 2207, 4-u-1 ESC, VTX, kamera, ELRS, elise 5″, LiPo 6S** | **da — ali ne klikom** | **Dron Centar, Novi Sad** (telefonom / na licu mesta) ili KupujemProdajem |
| **Pixhawk 6C Mini + naponski modul** | **da** | KupujemProdajem (traži fotografiju natpisa — mora *6C Mini*, ne 2.4.8), Dron Centar |
| Žica 14 AWG (2,5 mm²) za glavni vod | **da** | KP (silikonska), ili 2,5 mm² licnasti iz elektro-radnje |

### FPV pogon: Dron Centar, Novi Sad

Jedina prodavnica u Srbiji za koju je **potvrđeno** da prodaje pojedinačne FPV
komponente, a ne samo gotove dronove:

> **Dron Centar** · Venizelosova 11, Novi Sad · +381 65 994 24 02 · info@droncentar.rs
> · [droncentar.rs/fpv.html](https://droncentar.rs/fpv.html)

Njihova FPV stranica izričito navodi kategorije koje nam trebaju — *Frame,
Motori, ESC, Flight controller, Kamera, Video sistem (VTX), Antene, Baterije
(LiPo)* — i rade „custom build" po dogovoru. **Njihov veb-šop
(prodajadronova.com) je još „u izradi"**, pa se poručuje telefonom ili u radnji.

Kad ih zoveš, traži tačno ovo:

| stavka | traženo | zašto baš to |
|---|---|---|
| Motor | **2207, 1950–2150 KV, 6S**, nosač 16×16 M3 | manji KV ne daje obrtaje, 2306 je slabiji, A2212 ne ulazi u obzir |
| ESC | **4-u-1, 45–60 A, 30,5×30,5**, BLHeli_32 ili AM32, **bidirekcioni DShot** | bez bidirekcionog DShot-a nema RPM filtra, a on je obavezan |
| Kontroler | Strelica-K: **Pixhawk 6C Mini** (53,3×39×16,2) + naponski modul; Strelica-Q: **F405/F722, 30,5×30,5** | ArduPlane QuadPlane traži Pixhawk klasu; Betaflight steku je dosta F405 |
| Elise | **5×4,8×3** za let i **5×6,5×3** za sprint | korak je ono što diže krajnju brzinu |
| VTX | 5,8 GHz, 20×20, **podesiv do 25 mW**, u.FL izlaz | RATEL dozvoljava 25 mW EIRP |
| Kamera | analogna micro 19×19 | ležište u nosu je po toj meri |
| Prijemnik | **ELRS 2,4 GHz sa dva u.FL** („true diversity") | dve PCB antene u trupu |
| Baterija | **6S 1300 mAh, 100 C ili više** | za 300 km/h treba ~94 A |

Ako nešto od toga nemaju, drugi izvor je KupujemProdajem (linkovi pretrage su
niže).

### Šta je još provereno — i zašto nije prošlo

| izvor | nalaz |
|---|---|
| **elektromodul.rs** | radi. Ima **i M3 umetke** — 100 kom za 1.300 din, M3×4,6×5,7, „na lageru u Srbiji". *(Ranije sam napisao da imaju samo M4 — to je bilo netačno.)* Nema ništa od FPV pogona ni silikonsku žicu velikog preseka. |
| **malina314.com** | radi — Waveshare GNSS moduli (L76K 1.690 din, LC76G, LC29H). |
| **mikroprinc.com** | radi — konektori, kondenzatori, alat, žica do 1,5 mm². Nije FPV prodavnica. |
| **aldorshop.rs** (Novi Sad) | 3D štampa: 3DJAKE M3×5,7 umetci (50 kom ~562 din) i Spectrum ASA 275 tamno siva 1 kg. Sajt mi je odavde vratio **HTTP 429** (ograničenje broja zahteva), pa cene nisu potvrđene iz prve ruke. |
| **rcavioni.com** | radi, ali je **zaliha stara generacija**: SimonK ESC 30 A, HobbyKing motori 1000–2200 KV za avione, LiPo 3S/4S, elise 9–12″. **Nema 6S, nema 2207, nema DShot.** Ne može da nosi ovaj projekat. |
| **rcsrbija.rs** | radi, ali je to **DJI dealer** — gotovi dronovi i DJI rezervni delovi, ne komponente za sklapanje. |
| **elektroleum.rs** | **HTTP 403, Cloudflare.** Nije mogao da se proveri odavde — otvori ga ručno; asortiman je sličan elektromodul-u. |
| **eponuda.com, Kupindo, Limundo** | isti Cloudflare zid, nisu mogli da se provere automatski. Vrede ručno. |
| **fpv.rs** | domen je parkiran i **na prodaju**, nije prodavnica. |
| **prodajadronova.com** | veb-šop Dron Centra, **„u izradi"**. |
| elektromodil.rs | ne postoji (DNS ne odgovara). |

> **Zašto ne postoji „sve sa jednog srpskog sajta".** U Srbiji nema
> specijalizovane FPV veb-prodavnice. Elektronske komponente, 3D štampa i
> konektori su odlično pokriveni; moderan 5″ pogon na 6S nije, jer je to
> tržište malo i ide preko oglasa i jedne-dve radnje. To je stanje stvari, ne
> propust u projektu.

### Provereno sa elektromodul.rs

| deo | kom | cena/kom | link |
|---|---|---|---|
| Ugradni XT60 (Amass XT60H + XT60E, pozlaćeni) | 1 | **350** | [XT60E ugradni](https://elektromodul.rs/amass-xt60hxt60e-originalni-konektor-ugradni/) |
| XT60 par muški/ženski (na bateriju i na ESC) | 2 | **140** | [XT60 par](https://elektromodul.rs/xt-60-musko-zenski-konektor-cena-srbija/) |
| **JST XH2.54 7-pin** sa kablom 26AWG (balans 6S) | 1 | **73** | [XH 7-pin](https://elektromodul.rs/7-pin-muski-konektor-jst-xh2-54-cena-srbija/) |
| Servo MG90S metalni 9 g (elevoni) | 2 | **600** | [MG90S](https://elektromodul.rs/mg90s-metalni-servo-za-samoizgradnju/) |
| ili Servo SG90 180° (lakši, plastični zupčanici) | 2 | 350 | [SG90](https://elektromodul.rs/servo-motor-sg90-180-cena-srbija/) |
| **Neo-M8N GNSS modul** TTL, SMA, backup baterija | 1 | **2 000** | [Neo-M8N](https://elektromodul.rs/neo-m8n-gps-modul-za-mikrokontrolere/) |
| Pigtail **SMA → u.FL/IPEX RG178** (modul → keramička antena) | 1 | **220** | [SMA-uFL](https://elektromodul.rs/sma-na-ufl-ipex-rg178-pigtail-kabal-cena-srbija/) |
| **Flat PCB antena 2,4 GHz 4 dBi sa IPX/IPEX** (ELRS diverziti) | 2 | **130** | [PCB antena 4 dBi](https://elektromodul.rs/2-4ghz-4dbi-wifi-interna-antena-pcb-ipx-ipex/) |
| ili ista, 3 dBi, jeftinija | 2 | 100 | [PCB antena 3 dBi](https://elektromodul.rs/2-4ghz-wifi-antena-3dbi-u-fl-ipx-konektor-cena/) |
| **U.FL IPEX pigtail RG178** (5,8 GHz antena → VTX) | 1 | **300** | [u.FL pigtail](https://elektromodul.rs/u-fl-ipex-pigtail-kabl-rg178/) |
| u.FL-R-SMT konektor (rezervni, za lemljenje) | 2 | 170 | [u.FL konektor](https://elektromodul.rs/ipex-ipx-u-fl-r-smt-rf-koaksijalni-konektor-za-antenu/) |
| **Samolepljiva bakarna traka 20 mm × 10 m** (masa pod GNSS patch) | 1 | **820** | [bakarna traka](https://elektromodul.rs/samolepljiva-bakarna-traka-za-emi-zastitu-20mmx10m/) |
| AJ38 Mini DC-DC buck 5V–30V → 5V (napajanje servo/kamere) | 1 | **160** | [buck 5V](https://elektromodul.rs/aj38-mini-dc-dc-buck-step-down-5v-30v-na-5-v/) |
| Alat za utiskivanje navojnih umetaka M2–M8 (lemilica T12/936) | 1 | 1 400 | [alat](https://elektromodul.rs/alat-utiskivanje-navojnih-umetaka-m2-m8-lemilica-t12-936/) |
| ili samo vrhovi za postojeću lemilicu | 1 | 800 | [vrhovi](https://elektromodul.rs/vrhovi-za-lemilicu-utiskivanje-navojnih-umetaka-m2-m8-936/) |
| Mesingane matice za umetanje **M4×5×5** (50 kom) | 1 | 900 | [umetci M4](https://elektromodul.rs/mesingane-matice-za-umetanje-m4x5x5-50-komada/) |

| **Mesingani umetci M3** — set 100 kom, M3×4,6×5,7, „na lageru u Srbiji" | 1 | **1 300** | [umetci M3](https://elektromodul.rs/set-od-100-m3-mesinganih-umetnutih-navojnih-matica-za-3d-stampanje/) |

**Nije nađeno na elektromodul-u:** silikonska žica 20 AWG / 0,5 mm²,
žica 14 AWG, LiPo paketi, i ništa od FPV pogona.

> **Umetak M3×4,6×5,7 je tačno ono što model traži.** Rupa je `INS_D = 4.0` mm,
> dubina `INS_L = 6.0` mm — umetak spoljnog prečnika 4,6 se u nju utiskuje
> lemilicom, a dužina 5,7 staje u 6,0. Treba ih **31**, pa je set od 100
> dovoljan i za rezervu i za promašaje.

### Provereno sa malina314.com

| deo | cena | link |
|---|---|---|
| **Waveshare L76K Multi-GNSS** (GPS/BDS/GLONASS/QZSS, AT6558R, LNA + SAW filter, UART, 1PPS, backup baterija) | **1 690** | [L76K](https://malina314.com/proizvod/l76k-multi-gnss-module-supports-gps-bds-qzss/) |
| Waveshare LC76G / LC29H dual-band (RTK) | viši razred | [LC29H](https://malina314.com/proizvod/lc29h-series-dual-band-gps/) |

L76K je jeftiniji i ima ugrađen LNA, ali daje **samo NMEA**. Za ArduPlane je
u-blox (UBX protokol, Neo-M8N) ugodniji jer daje i brzinu po osama i status
fiksa u jednom paketu.

### KupujemProdajem — keramička GNSS antena (provereni oglasi)

| deo | cena | link |
|---|---|---|
| **Keramička GPS antena**, aktivna (LNA), GPS/GLONASS/BeiDou, **IPX (u.FL)**, 1575,42 MHz, 3–5 V, **28 × 28 × 7,2 mm**, NOVO, Beograd | **360** | [oglas 137256486](https://www.kupujemprodajem.com/elektronika-i-komponente/moduli-za-samoizgradnju/keramicka-gps-antena/oglas/137256486) |
| Aktivna keramička GPS antena, 1575 MHz, 50 Ω, gain >3 dBic na 7×7 cm masi | 400 | [oglas 60175411](https://www.kupujemprodajem.com/auto-oprema/navigacije-oprema/aktivna-keramicka-gps-antena/oglas/60175411) |

**Prva je ona koja je ušla u model** — dimenzije i u.FL su poznati, ležište u
nosu je napravljeno po njima.

### KupujemProdajem — FPV pogon i elektronika

Ovo je **drugi izvor za isti pogon** — prvi je Dron Centar iz Novog Sada
(gore). Oglasi na KP se menjaju iz dana u dan, pa ovde idu **linkovi pretrage**
i realni opsegi cena, ne cene koje bi za nedelju bile lažne. Pretraga na KP radi
u pregledaču (JavaScript), pa se ne može proveriti automatski.

| deo | kom | opseg | pretraga |
|---|---|---|---|
| Motor **2207, 1950–2150 KV** (6S) | 4 | 2 500–4 500/kom | [2207 motor](https://www.kupujemprodajem.com/pretraga?keywords=2207%20motor) · [brushless 2207](https://www.kupujemprodajem.com/pretraga?keywords=brushless%20motor%202207) |
| **4-u-1 ESC 45–50 A**, 30,5 × 30,5, BLHeli_32/AM32 | 1 | 5 000–9 000 | [4in1 ESC](https://www.kupujemprodajem.com/pretraga?keywords=4in1%20esc%20fpv) |
| **Kontroler leta** F405/F722, 30,5 × 30,5 | 1 | 4 000–8 000 | [flight controller](https://www.kupujemprodajem.com/pretraga?keywords=flight%20controller%20f405) |
| Elise **5×4,8** (i **5×6,5** za sprint) | 8+8 | 400–900/set 4 | [elise 5 inca](https://www.kupujemprodajem.com/pretraga?keywords=elise%205%20inca%20fpv) |
| **VTX 5,8 GHz** 20×20, do 25 mW za RATEL | 1 | 2 500–5 000 | [vtx 5.8](https://www.kupujemprodajem.com/pretraga?keywords=vtx%205.8%20fpv) |
| **FPV kamera** micro 19×19 | 1 | 2 000–4 000 | [fpv kamera](https://www.kupujemprodajem.com/pretraga?keywords=fpv%20kamera%20micro) |
| **ELRS 2,4 GHz prijemnik**, po mogućstvu „true diversity" (2 × u.FL) | 1 | 1 500–3 500 | [elrs prijemnik](https://www.kupujemprodajem.com/pretraga?keywords=elrs%20prijemnik) |
| **LiPo 6S 1300 mAh**, **100 C ili više** (za 92 A) | 2 | 6 000–11 000 | [6s 1300](https://www.kupujemprodajem.com/pretraga?keywords=lipo%206s%201300) |
| Silikonska žica **0,5 mm² / 20 AWG**, crna i crvena, po 2 m | 1 | 300–800 | [silikonska zica 20awg](https://www.kupujemprodajem.com/pretraga?keywords=silikonska%20zica%2020awg) |
| Žica 14 AWG za XT60 (0,5 m) | 1 | 400–900 | [silikonska zica 14awg](https://www.kupujemprodajem.com/pretraga?keywords=silikonska%20zica%2014awg) |
| Vijci M3 (8/10/12/16/20 mm), inbus, komplet | 1 | 800–1 500 | [vijci m3 komplet](https://www.kupujemprodajem.com/pretraga?keywords=vijci%20m3%20inbus%20komplet) |
| **ASA filament, siva, Nature3D**, 1 kg | 1–2 | 2 500–3 500 | [asa filament](https://www.kupujemprodajem.com/pretraga?keywords=asa%20filament) |
| Aluminijumski profil **2020, 800 mm** + T-matice M6 (rampa) | 1 | 1 200–2 500 | [profil 2020](https://www.kupujemprodajem.com/pretraga?keywords=aluminijumski%20profil%202020) |
| Potisne sipke 1,2 mm + klevis za elevone | 1 | 300–700 | [potisne sipke rc](https://www.kupujemprodajem.com/pretraga?keywords=potisne%20sipke%20rc) |

> **Ako 14 AWG silikonsku žicu ne nađeš:** u svakoj elektro-radnji u Srbiji ima
> **licnasti 2,5 mm² (H07V-K)**, što je isti presek. Električno radi bez primedbe;
> krući je i izolacija mu je PVC, pa pri lemljenju greje opreznije i ne savijaj ga
> u oštar ugao uz konektor. Silikonska žica je bolja, ali nije uslov.

> **ASA siva:** pored KP, ima je i [aldorshop.rs](https://aldorshop.rs) iz Novog
> Sada (Spectrum ASA 275 tamno siva, 1,75 mm, 1 kg) — oni drže i 3DJAKE M3
> umetke. Taj sajt mi je iz ove sesije vratio HTTP 429, pa cenu proveri sam.

### Gruba cena

| grupa | din |
|---|---|
| FPV pogon (4 motora, ESC, FC, VTX, kamera, ELRS, elise) | 28 000 – 48 000 |
| 2 × LiPo 6S 1300 100C | 12 000 – 22 000 |
| GNSS (Neo-M8N + keramička antena + pigtail + bakarna traka) | 3 400 |
| Konektori, antene 2,4 GHz, buck, servo, umetci, žica, vijci | 4 500 – 6 500 |
| ASA siva 1 kg (potrebno ~0,9 kg za ceo dron i rampu) | 2 500 – 3 500 |
| Rampa (profil 2020, M8/M6, T-matice) | 2 500 – 4 000 |
| alat za umetke (jednom) | 800 – 1 400 |
| **ukupno** | **≈ 54 000 – 88 000 din** |

Bez alata i bez druge baterije, donja granica je oko **45 000 din**.

---

## Sve od štampe — nema aluminijumske cevi

Do ove verzije su kroz dron išle **dve kvadratne Al cevi 10×10×1**, prekrštene u
glavčini, i one su nosile krakove. Sada ih nema: nosač je sam štampani krak.

### Da li štampana ASA to može da iznese

Poređenje krutosti preseka (moment inercije na savijanje u pravcu potiska):

| nosač | moment inercije *I* | odnos |
|---|---|---|
| Al cev 10×10×1 | ≈ 492 mm⁴ | 1× |
| štampani krak, profil 42 × 13,6 sa zidom 1,4 i rebrima | ≈ 20 000 mm⁴ | **≈ 40×** |

Razlog nije materijal nego **visina preseka**: krak je 42 mm dubok u pravcu leta,
a cev je bila samo 10 mm. Aluminijum je oko 25× krući od ASA po modulu
(70 GPa : 2,6 GPa), ali 40× veći moment inercije to natkriljuje — štampani krak
je u celini **oko 1,6× krući** od rešenja sa cevi.

Naprezanje: potisak jednog motora na 2207/6S je ~1,2 kg, krak 79 mm od glavčine
do gondole → moment ≈ 0,93 Nm, otporni moment preseka ≈ 1500 mm³ →
**σ ≈ 0,6 MPa**. ASA puca oko 40 MPa, a između slojeva oko 25 MPa. Sigurnost je
oko **40×**, pa opterećenje u letu nije ni blizu granice.

Prva sopstvena frekvencija kraka je procenjena na **410–460 Hz**, a motor na
35 000 o/min daje osnovnu na ~583 Hz. Razmak nije velik, pa je **obavezan filter
vođen obrtajima motora**: na Pixhawk-u harmonijski notch iz ESC telemetrije
(`INS_HNTCH_MODE = 3`), na Betaflight-u bidirekcioni DShot + RPM filter. Sa
cevima bi prva sopstvena bila oko 350 Hz, dakle ni to nije bilo bolje.

**Šta se zaista gubi:** otpornost na udarac. Al cev se iskrivi i ispravi, a
štampani krak se lomi. Zato je krak **zasebni deo koji se menja za 2 vijka** —
jedan krak je ~45 g ASA i oko 2 h štampe.

### Kako krak stoji u glavčini

Nema više zavrtnja kroz cev. Krak ima **štampani čep** 24 × 9,4 mm, ulazi 22 mm
radijalno u leglo u glavčini i zaključava se **sa dva M3 odozdo** u mesingane
umetke u čepu. Kablovi motora idu **kroz šupalj čep** i izlaze u glavčinu, pa na
trupu nema nijednog bočnog proreza.

Glavčina je dobila **četiri pune radijalne grede** (od ose do r = 36) i četiri
rebra na 0/90/180/270° protiv uvijanja.

### Zašto su krakovi bili pomereni po Z — a sada nisu

Ovo je bilo pitanje: krakovi su stajali na `z = +8` (45°/225°) i `z = −6`
(135°/315°), dakle **14 mm razmaka**, nesimetrično.

Jedini razlog je bio **geometrijski**: dve prekrštene cevi se ne mogu probiti
jedna kroz drugu. Cev je 10 mm visoka, plus 4 mm veza u glavčini → 14 mm razmaka
po osi. Ništa aerodinamično, ništa strukturno — samo „dve cevi moraju da prođu
jedna pored druge".

To je plaćalo tri stvari:

1. **Dva para elisa nisu bili u istoj ravni** (razmak 14 mm), pa su se zadnji
   motori vukli kroz zavetrinu prednjih drugačije od obrnutog para → blaga
   razlika u potisku i više šuma za filtere.
2. **Glavčina je morala biti 50 mm visoka** da primi oba mosta.
3. **Nesimetrija u propinjanju i valjanju** — dijagonale A i B nisu identične,
   što je u letu moralo da pokupi PID.

Bez cevi svega toga nema: **sva četiri kraka su u istoj ravni (w = 0)**, sve
četiri elise u istom disku, i sva četiri kraka su **isti deo**. Simetrija je
sada potpuna.

---

## Krila (varijanta „Strelica-K") — prednosti, mane, procena

Krilo je **dodato**, a stabilizatori na repu su **ostali**. Prvo zašto nisu
zamenjeni, pa onda šta krilo donosi.

### Zašto stabilizatori ostaju

1. **Oni su stajni trap.** Tailsitter sleće na rep; bez njih nema na čemu da
   stoji ni na rampi ni na zemlji.
2. **Krilo samo nema dovoljno repnog kraka.** Elevoni daju kontrolu, ali ne i
   sopstvenu stabilnost po propinjanju. Sa X-repom neutralna tačka pada na
   `z = −65,2`, a težište je na `z = −45,9` → **rezerva 19,3 mm = 21,5 % tetive**.
   Bez repa bi rezerva bila oko 15 %, pa bi dron bio nervozniji u propinjanju i
   osetno slabiji po pravcu (skretanje).
3. **Koštaju 0,147 N od 4,09 N** budžeta otpora — 3,6 %. Nema šta da se uštedi.

X-rep (45°) radi istovremeno i kao vertikalni i kao horizontalni stabilizator,
po `cos²45 = 0,5` na svaku osu. To je standardno rešenje za tailsittere.

### Geometrija krila

| veličina | vrednost |
|---|---|
| raspon | 500 mm |
| tetiva (pravougaono krilo) | 90 mm |
| površina | 4,50 dm² |
| vitkost (AR) | 5,56 |
| profil | **ravno dno**, debljina 12 %, raspored po NACA 4-cifrenom nizu |
| napadna ivica | `z = −30` (spoj glavčine i donjeg trupa) |
| ramenjača | 30 % tetive, `z = −57`, presek 22 × 7,4 mm |
| elevoni | 26 % tetive, od `|y| = 118` do `246` mm |
| servo | 2 × MG90S/SG90 9 g, u krilu, blister na trbuhu |
| masa (oba krila + elevoni + ramenjača + kapci) | ≈ 175 g štampe |

**Ravno dno nije kompromis nego izbor.** Tri razloga:
- **Štampa bez ijedne podrške** — ravna strana leži na podlozi, gornjaka je
  kupola najvećeg nagiba ~20°.
- Tailsitter uvek leti **istom stranom nagore**, pa nadvišenje (camber) nije
  problem kao na simetričnom profilu — nego prednost (veći *C*L max).
- Nema šava po napadnoj ivici, koji bi imao simetrični profil štampan u dve
  polovine.

Krilo prolazi **između diskova elisa**: diskovi su centrirani na 45°, pa im je
najmanje `|x| = 81,3 − 63,5 = 17,8 mm`, a krilo stoji u `x ∈ [−10,8, 0]`.
Provereno zazorom u modelu: **8,2 mm** na strani −X, 12,7 mm na strani +X.

### Prolazna ramenjača

Krilo ne može da prođe kroz trup — tu je baterija (`z = −149…−71`). Zato kroz
trup prolazi samo **ramenjača**: jedan štampani nosač 180 mm, kroz ojačani
prolaz u donjem trupu na `z = −57`, dakle **14 mm iznad gornje ivice baterije**.
Oba krila se na nju vežu sa po **dva M3 kroz ravno dno** u mesingane umetke.

Savijanje u korenu: `M = 0,51 Nm` pri 1 g → σ ≈ 2,4 MPa; pri 5 g → 12 MPa.
Sigurnost preko 3× na graničnom opterećenju.

### Šta krilo donosi, u brojevima

Oba broja su na **162 km/h (45 m/s)**, iz istog budžeta otpora:

| | otpor | čemu
|---|---|---|
| bez krila (Strelica-Q) | **6,78 N** | trup mora da se nakloni ~30°, pa poprečni otpor (bočna površina 345 cm²) nosi većinu |
| sa krilom (Strelica-K) | **4,09 N** | krilo nosi, trup leti na ~1°, poprečnog otpora praktično nema |

To je **40 % manje otpora u krstarenju**, i to je cela poenta krila. Parazitni
otpor je *porastao* (krilo je +0,90 N), ali je naklon trupa pao sa 30° na 1°.

Ostalo:

| | bez krila | sa krilom |
|---|---|---|
| otpor na 162 km/h | 6,78 N | **4,11 N** |
| najbolja finesa (L/D) | — | **7,1 na 69 km/h** |
| brzina prevlačenja | — | 68 km/h |
| opterećenje krila | — | 236 g/dm² |
| masa | ≈ 885 g | **≈ 1060 g** |
| autonomija (6S 1300) | ~3,5 min | **~18–22 min** |
| domet u jednom letu | ~5 km | **~25–30 km** |

### Mane, bez ulepšavanja

1. **Masa prelazi 900 g.** Sa krilom i Pixhawk-om je ~1105 g, pa dron više nije u
   klasi do 900 g (EU C1 / „otvorena kategorija A1"). Vidi odeljak o pravilima.
2. **Betaflight ne ume prelaz.** Za tailsitter sa elevonima treba
   **ArduPlane (QuadPlane, frame tailsitter)** ili **INAV**. Betaflight ostaje
   samo za varijantu bez krila.
3. **Dva servo-a i dva blistera.** Blisteri na trbuhu krila su 5,4 mm visoki i
   koštaju 0,091 N (2,2 %). Sa 5 g servo-om (debljina 8,8 mm) blister bi pao na
   ~2 mm, ali 5 g servo nije na spisku naših izvora.
4. **U visenju krilo je jedro.** Postrance predstavlja do 450 cm² — na vetru
   treba visiti **nosom u vetar**, ne bočno.
5. **Rampa postaje nezgodnija.** Raspon 500 mm znači da krila moraju da budu
   iznad svega oko šine. Krila se vezuju za ramenjaču sa 4 vijka, pa se za
   transport i za lansiranje po potrebi skidaju za minut.

### Koja varijanta

U `cad/strelica.py` postoji prekidač:

```python
WING = True    # Strelica-K: sa krilom, elevoni, Pixhawk + ArduPlane QuadPlane
WING = False   # Strelica-Q: samo stabilizatori, Betaflight stek, ~870 g
```

Oba izvoza rade iz istog fajla.

---

## Brzina — šta je realno i šta treba za 300 km/h

Cilj je bio **oko 300 km/h**. Odgovor: **dostižno je, ali kao sprint od pola
minuta, i samo sa elisom koraka ~6″.** Sa standardnom 5×4,8 nije.

Model je u `cad/strelica.py` (`perf_report`) i rešava dve granice koje rade
jedna protiv druge.

### Granica 1 — snaga

Raspoloživo, sa realnim brojevima:

| | vrednost |
|---|---|
| napon ćelije **pod opterećenjem** (6S 1300 na ~110 A) | 3,55 V → 21,3 V |
| struja po motoru, kratkotrajno | 28 A (4 × 28 = **112 A**) |
| električna snaga | 2385 W |
| → na vratilima (ESC 0,95 × motor 0,82) | **1858 W** |

Potrebno za 300 km/h (83,3 m/s):

| | vrednost |
|---|---|
| otpor na 83,3 m/s | **12,6 N** |
| propulzivna snaga | 1050 W |
| na vratilima (elisa 0,70) | **1518 W** |
| iz baterije | **1948 W** |
| struja sa 6S | **≈ 92 A** |

Dakle snaga **jeste** dovoljna: 1518 od 1858 W, to je 82 % budžeta. Granica
snage je na **322 km/h**.

Ali: 92 A iz 6S 1300 mAh je **~70 C**. Pakete to izdrže kratko. Vreme na punoj
snazi: `1,3 Ah / 92 A ≈ 51 s`, a realno **~35–40 s** jer paket ne sme do nule.
I 2207 motor na 480 W po motoru pregreje za manje od pola minuta. **To je dash,
ne krstarenje.**

### Granica 2 — korak elise

Elisa ne može da pogura vazduh brže od svoje brzine koraka. Sa `slip = 0,85`:

| elisa | o/min (granica) | max brzina | šta je granica |
|---|---|---|---|
| **5×4,8** | 38 340 (električna) | **238 km/h** | **korak** |
| **5×6,5** | 38 340 (električna) | **322 km/h** | i korak i snaga, poklapaju se |

Granica vrha lopatice (helikoidni Mah ≤ 0,80) daje 40 904 o/min, pa ona nije
ono što prvo zaustavi — ali je blizu: na 5″ elisi je 38 340 o/min već
**Mah 0,70 na vrhu**, pa iznad toga elise počinju da se raspadaju i da gube
efikasnost. Preko 40 000 o/min sa 5″ elisom nema smisla ni pokušavati.

Model direktno kaže: **za 300 km/h treba korak od 6,04″**.

### Zaključak

| konfiguracija | procena max |
|---|---|
| Strelica-K, 5×4,8 | **238 km/h** |
| Strelica-K, **5×6,5** | **322 km/h** (sprint ~35 s) |
| Strelica-Q (bez krila), 5×4,8 | **148 km/h** — trup na 30° napadnog ugla pojede sve |

**Krilo je uslov za svaku brzinu preko ~180 km/h.** Bez krila trup mora da se
nakloni 30–40° da bi nosio, a tada otpor nije trenje nego poprečni otpor
tela — na 162 km/h to je 6,78 N prema 4,11 N sa krilom.

### Ako hoćete više od 322 km/h

Redom po koristi:

1. **Korak 7″ na 5″ elisi** (5×7 postoji) → granica koraka ide na ~347 km/h,
   ali struja raste na ~105 A i motor 2207 to ne vozi dugo.
2. **4S umesto 6S sa većim Kv** ne pomaže — snaga je ista, struja veća.
3. **Manja elisa, više obrtaja** ne pomaže: Mah na vrhu je već 0,70.
4. **Motor 2306/2207 sa 2400 Kv i ESC 60 A**, 6S 1800 mAh → ~2,6 kW električno,
   granica snage ~360 km/h. Masa raste na ~1,25 kg, prevlačenje na 74 km/h.
5. **Smanjiti otpor.** Najveće stavke na 162 km/h su krilo (0,90 N), trup
   (0,62 N), motori i glavčine elisa (0,61 N) i krakovi (0,55 N). Motori su
   0,61 N i tu se ne može mnogo — to su četiri cilindra Ø 28 u struji.
   Krakovi bi se smanjili dizanjem R_MOT (duža dijagonala, više krila u struji) —
   nema koristi.

### Budžet otpora na 162 km/h (45 m/s), Strelica-K

Ukupno **4,09 N**, ekvivalentna ravna ploča **33,0 cm²**:

| stavka | N | % |
|---|---|---|
| krilo — trenje, oblik i spoj | 0,898 | 21,9 |
| trup — trenje i oblik | 0,617 | 15,1 |
| motori i glavčine elisa | 0,611 | 14,9 |
| krakovi — trenje i oblik | 0,548 | 13,4 |
| trup — dno (baza) | 0,269 | 6,6 |
| gondole — trenje i oblik | 0,204 | 5,0 |
| gondole — tupa kapa | 0,158 | 3,9 |
| stabilizatori | 0,147 | 3,6 |
| gondole — dno oko motora | 0,122 | 3,0 |
| klizači za šinu | 0,103 | 2,5 |
| blisteri servo | 0,091 | 2,2 |
| krakovi — tupa izlazna ivica | 0,057 | 1,4 |
| trup — stepenice | 0,000 | 0,0 |
| **antene (sve unutra)** | **0,000** | **0,0** |

Model je procena prvog reda (Prandtl–Schlichting trenje, Raymer/Hoerner faktori
oblika, Allen–Perkins poprečni otpor). Ne zamenjuje merenje — ali pokazuje gde
je šta i koliko vredi.

---

## Antene — sve unutra, nula otpora

Pošto u dronu više nema ni jednog metalnog dela nosača, **ASA je prozirna za
radio** i antene mogu da uđu unutra. To je rešilo dve stvari odjednom: otpor
antene je pao sa **0,450 N na 0,000 N**, i nema više štrčeće antene koja se
lomi pri sletanju na rep.

### 5,8 GHz video — namotana od žice 0,5 mm², na štampanom kalupu

Ideja sa namotavanjem žice je dobra i radi. Trolisna antena („cloverleaf") je
kružno polarizovana, ima „krofnu" oko svoje ose, i pravi se tako što se **tri
petlje obima jedne talasne dužine** saviju i raskrile na 45°.

| | 5,8 GHz | 2,4 GHz |
|---|---|---|
| talasna dužina λ | 51,69 mm | 124,9 mm |
| obim jedne petlje | λ = 51,69 mm | λ = 124,9 mm |
| **prečnik trna na kalupu** = λ/π | **16,45 mm** | **39,8 mm** |
| broj listova | 3 na 120° | 3 na 120° |
| ukupna žica (3 lista + stablo) | ~175 mm | ~400 mm |

Žica **0,5 mm² = Ø 0,8 mm** je za 5,8 GHz skoro idealna: dubina prodiranja
(skin depth) bakra na 5,8 GHz je 0,86 µm, pa je presek nebitan, a 0,8 mm daje
širok radni pojas i petlju koja sama drži oblik. Kalup je štampan deo
`kalup_antene_58.stl`:

- tri trna Ø 16,45 mm, tangentna, na poluprečniku 9,5 mm
- **kapa trna prepušta 1,2 mm** — žica upada u žleb i ne skače (prepust od
  1,2 mm se štampa bez podrške)
- centralna rupa Ø 2,2 za RG178 / u.FL pigtail
- dva ureza za početak i kraj žice
- tri tačkice za oznaku (3 lista)

`kalup_antene_24.stl` je isti kalup za 2,4 GHz (Ø 95,7 mm ploča).

**Kako se radi:** žica se namota u tri petlje oko trnova (svaka petlja tačno
jedan obim trna), krajevi se spoje u centru, petlje se izvade i raskrile rukom
na ~45° od ose, pa se spoje na koaksijal — **tri petlje na unutrašnju žilu,
oplet na oplet**. Gotova antena je oko Ø 23 mm, dužine ~26 mm sa stablom.

**Gde stoji:** u gornjem delu trupa, na `z = 66`, u štampanom nosaču
`nosac_antene`, **osom duž X**. To je važno: trolisna antena ima nule duž svoje
ose. Sa osom duž X, u krstarenju nule gledaju **nagore i nadole**, a „krofna"
pokriva ceo horizont — uključujući pilota. Da je osa duž trupa, nule bi gledale
napred i nazad, pa bi se veza gubila kad dron leti prema vama.

Alternativa ako nećete da motate: **gotova 5,8 GHz antena sa u.FL** se nasadi u
isti nosač, samo se koaksijal ne lemi.

### 2,4 GHz ELRS — flat PCB antene lepljene na šasiju

Za upravljanje je flat PCB antena bolji izbor od namotane: na 2,4 GHz je petlja
Ø 39,8 mm prevelika da bi lepo stala, a gotova flat antena sa u.FL košta
**100–130 din**, teži ~1,5 g i lepi se direktno na unutrašnju stranu trupa.

Gornji deo trupa ima **dva ravna ležišta na 60° i 300°**, dužine 46 mm, dakle
pod **120° jedan prema drugom**. To je prava diverziti postavka: ELRS prijemnik
sa dva u.FL ulaza (npr. ELRS 2,4 „true diversity") bira jači, i nema
orijentacije u kojoj su obe antene u nuli.

Ležišta su 1,6 mm udubljena, pa antena legne u ravan i ne pravi izbočinu
unutra. Lepi se dvostranom lepljivom trakom koja već dolazi na antenu.

> Zašto ne namotati i 2,4 GHz: može, kalup je priložen
> (`kalup_antene_24.stl`), ali petlja od Ø 39,8 mm u trupu Ø 72 mm ostavlja
> svega 16 mm sa svake strane, a flat PCB je 15× manja i 8× lakša za istu
> dobit. Kalup je tu ako radite zemaljsku antenu, gde veličina ne smeta.

### Keramička aktivna GNSS antena, unutra

Antena je nađena na KupujemProdajem i ušla je u model:

- **„Keramička GPS antena", 360 din, Beograd, NOVO** —
  [oglas 137256486](https://www.kupujemprodajem.com/elektronika-i-komponente/moduli-za-samoizgradnju/keramicka-gps-antena/oglas/137256486)
- ugrađen pojačavač niskog šuma (dakle **aktivna**), GPS/GLONASS/BeiDou
- **IPX (u.FL) konektor**, pigtail ~6 cm
- 1575,42 MHz, 3–5 V DC, −40…+85 °C
- **28 × 28 × 7,2 mm**

Drugi oglas, ako prvi nestane:
[oglas 60175411](https://www.kupujemprodajem.com/auto-oprema/navigacije-oprema/aktivna-keramicka-gps-antena/oglas/60175411),
400 din — 1575 MHz, 50 Ω, ali bez datih dimenzija i konektora.

**Ležište u nosu.** Patch antena mora da gleda u nebo i mora da ima masu pod
sobom. Problem je što tailsitter menja orijentaciju: u visenju nos gleda u
zenit (+Z), u krstarenju gleda napred, a „gore" je −X. Zato je ležište nagnuto
na **50° od ose trupa ka −X** — to je polovina ugla između dva zenita, pa je
antena u obe faze leta na ≤ 25° od idealnog. Gubitak na 25° je ~1 dB.

**Masa (ground plane).** Oglas kaže „maximum gain >3 dBic based on 7×7 cm" —
7 cm masa u trup Ø 72 mm ne ulazi. U model je ušla **masa 42 × 42 mm**:
samolepljiva bakarna traka za EMI zaštitu, 20 mm × 10 m, 820 din na
elektromodul-u — tri trake jedna preko druge daju 42 × 60, pa se iseče na meru
i zalemi na oplet pigtaila. Manja masa znači **oko 1,5 dB manje dobiti** i malo
slabije potiskivanje odraza od zemlje; sa aktivnom antenom i modernim
prijemnikom to je u praksi 1–2 satelita razlike, ne razlika između rada i
nerada.

Ležište ima i prolaz Ø 4 za u.FL pigtail do GNSS modula na palubi nosa.

> **GNSS modul mora imati u.FL (IPX) ili SMA.** Neo-M8N sa elektromodul-a
> (2000 din) ima SMA, pa ide preko „SMA na uFL IPEX RG178" pigtaila (220 din).
> Waveshare L76K sa malina314 (1690 din) je takođe opcija, ali daje samo NMEA —
> za ArduPlane je u-blox (UBX) ugodniji.

---

## Aerodinamika spoljnog obrisa

Pre bilo kakvog crtanja, model računa **budžet otpora** — otpor razbijen po delovima, metodom
zbira komponenti (Hoerner / Raymer): trenje ravne ploče po okvašenoj površini, faktor oblika po
vitkosti, otpor stepenica prema debljini graničnog sloja, otpor dna i otpor vitkog tela pri
napadnom uglu. Pokreće se sa `python cad/strelica.py --check`, rezultat je u `izvestaj.json`
pod `aerodinamika`.

### Zašto McCoy ovde ne pomaže

Niskootporni oblici projektila kod Roberta McCoya (*Modern Exterior Ballistics*) rangiraju se po
**talasnom otporu** — otporu koji nastaje od udarnih talasa iznad Maha ~0,8. Strelica leti na
162 km/h, što je **Mah 0,13**. Na toj brzini talasnog otpora nema uopšte, pa ceo taj poredak
oblika nosa prestaje da važi. Sam McCoy u tekstu kaže da su ti oblici „najniži otpor u porodici
ogiva kružnog luka”, a ne apsolutni minimum, i upozorava da se zaključci ne prenose na druge
oblike ni na druge brzine.

Za podzvučno telo obrtanja merodavno je nešto drugo: Myring (1981) daje vitkost oko **5–5,5** kao
optimum po zapremini, a Kraljevsko vazduhoplovno društvo primećuje da pri istoj vitkosti sam
obris menja koeficijent otpora za ~10 %. Strelica je na vitkosti **5,07**.

Praktično: po budžetu ispod, oblik nosa vredi ~0,1 N od 3,1 N. Nos nikad nije bio problem.

### Budžet otpora na 162 km/h (45 m/s) — šta je dalo redizajn obrisa

Ovo je poređenje **pre i posle preoblikovanja trupa, krakova i repa**, na
varijanti **bez krila**. Aktuelni budžet za Strelicu-K je u odeljku o brzini.

Osno strujanje (α = 0°) — vertikalni sprint i penjanje sa rampe:

| Stavka | Pre | Posle | |
|---|---|---|---|
| krakovi — trenje i oblik | 0,885 N | 0,548 N | −38 % |
| krakovi — tupa izlazna ivica | 0,238 N | 0,057 N | −76 % |
| trup — stepenice | 0,619 N | 0,000 N | nestale |
| trup — dno (baza) | 0,627 N | 0,269 N | −57 % |
| trup — trenje i oblik | 0,580 N | 0,617 N | +6 % (duži rep) |
| gondole — tupa kapa | 0,327 N | 0,158 N | −52 % |
| antena 5,8 GHz | 0,450 N | 0,085 N | −81 % |
| *(u aktuelnoj verziji antena je unutra:* | | **0,000 N** | *−100 %)* |
| klizači za šinu | 0,180 N | 0,103 N | −43 % |
| gondole — trenje, dno | 0,351 N | 0,326 N | — |
| stabilizatori | 0,127 N | 0,147 N | +16 % (veći) |
| motori i glavčine elisa | 0,611 N | 0,611 N | nepromenjeno |
| **ukupno osno** | **5,34 N** | **3,12 N** | **−42 %** |
| ekvivalentna ravna ploča | 43,1 cm² | 25,2 cm² | −42 % |

Pri napadnom uglu 30° (brz horizontalni prolaz): **8,01 N → 6,84 N, −15 %.**

### Zašto je dobitak u horizontali manji

Kvadrokopter nema krila — vertikalnu silu daje nagnuti potisak. Da bi išao brzo, mora da se
nagne, i tada trup **ne leti duž struje nego pod uglom**. Na 30° napadnog ugla otpor više nije
otpor trenja nego **poprečni otpor** vitkog tela, a on zavisi samo od bočne površine (339 cm²),
ne od toga koliko je obris gladak. Zato osni otpor pada za 42 %, a stvarni za 15 %.

Jedini veliki preostali potez tu je manja bočna površina (kraći ili tanji trup) ili prava krila,
koja bi nosila deo težine pa bi dron leteo položenije, sa manjim napadnim uglom.

**To je tačno ono što je posle i urađeno** — vidi odeljak „Krila". Sa krilom
napadni ugao u krstarenju pada sa 30° na ~1°, pa otpor na 162 km/h ide sa
**6,78 N na 4,22 N**, iako je parazitni otpor *porastao* zbog krila.

### Šta je konkretno promenjeno

1. **Presek kraka.** Bio je tup: tetiva 33 mm, debljina 14 mm (**t/c 42 %**) i izlazna ivica
   debela 6 mm. Sada je simetričan profil sa rasporedom debljine NACA 4-cifrenog niza, max
   debljina na 30 % tetive: tetiva 42 mm, debljina 13,6 mm (**t/c 32 %**), izlazna ivica 1,4 mm.
   Faktor oblika po Hoerneru pada sa 3,71 na 2,33.
2. **Koren kraka.** Tetiva uz trup je 1,3× veća i postepeno se vraća na nominalnu do r = 50 mm —
   klasično korensko zaobljenje, smanjuje otpor spoja (faktor interferencije 1,30 → 1,15).
3. **Vrh kraka.** Tetiva se povlači tako da izlazna ivica završi tačno u motorskoj ravni, pa krak
   ne ulazi u disk elise. Zazor elisa–krak 14 mm.
4. **Glavčina u ravni sa trupom.** Bila je prsten ⌀75 na trupu ⌀72 — stepenica 1,5 mm duž 50 mm.
5. **Spoj repa u ravni.** Suknja repa je bila ⌀79 preko trupa ⌀72 — stepenica **3,5 mm** okrenuta
   pravo u struju. Sada dno trupa ima upušteni ležaj ⌀65, suknja je ⌀72 i spolja je glatko.
   Zubi bajoneta su se preselili na taj ležaj; menjanje baterije radi isto, okretom od 25°.
6. **Rep.** Konus je bio 19,9° — strujanje se odvajalo odmah na ramenu, pa je dron vukao mrtvu
   zonu prečnika 73 mm. Sada je 11,3° na 55 mm, strujanje ostaje priljubljeno, a baza je ⌀50.
7. **Kapa gondole.** Bila je vitkosti 0,38 (skoro polulopta). Sada 0,94.
8. **Antena.** Prvo je rupa za SMA nagnuta 55° unazad (−0,37 N), a potom je, pošto u nosaču
   više nema metala, **cela antena preseljena u trup** — ostatak od 0,085 N je otišao na nulu.
   Vidi odeljak „Antene".
9. **Stopa klizača.** Okrugla ⌀14 postala je elipsa 14×34 mm u pravcu leta.

---

## Stabilizatori na repu

Na repu su **četiri peraja** raspona 140 mm i debljine 2,6 mm. Štampaju se **u komadu sa repom** —
nema vijaka, umetaka ni spoja koji puca pri grubom sletanju. Zadnja ivica svakog peraja je ujedno
oslonac pri sletanju, pa posebnih nogu nema.

| Veličina | Bočna površina | Centar pritiska | Rezerva stabilnosti |
|---|---|---|---|
| bez stabilizatora | 283 cm² | 23 mm **ispred** težišta | −0,33 kalibra — nestabilno |
| **r = 70 mm (ugrađeno)** | 345 cm² | 5 mm **iza** | +0,07 kalibra |
| r = 80 mm (raspon 160) | 359 cm² | 10 mm iza | +0,14 kalibra |
| r = 90 mm (raspon 180) | 374 cm² | 15 mm iza | +0,21 kalibra |

Procena je po bočnoj projekciji (Barrowman-ov pristup za male napadne uglove): nos, trup, rep,
krakovi i peraja, svaki sa svojom površinom i težištem, pa težinski prosek = centar pritiska.
Rezerva je rastojanje CP−CG izraženo u kalibrima (1 kalibar = 72 mm, prečnik trupa). Produženi
rep iz aerodinamičke prerade pomerio je rezervu iz neutralne u blago pozitivnu.

**Pošteno o tome.** Ovo nije raketa i neće biti: trup je dugačak svega 4,9 kalibara, pa bi za pravu
strelastu stabilnost (0,5–1 kalibar rezerve) bila potrebna 2–3 puta veća peraja. Takav rep bi se
opirao komandi i hvatao udare vetra u lebdenju — za letelicu kojom se upravlja žiroskopom to je
mana, ne vrlina. Cilj je zato **neutralno**: peraja ubijaju nasumično okretanje u brzom horizontalnom
letu i pri obaranju nosa, a stabilnost u lebdenju drži FC. Ako hoćeš veću rezervu, promeni
`FIN_R_TIP` u `cad/strelica.py` na 80 ili 90 — sve ostalo (masa, težište, provera sudara sa rampom,
staje li rep na ploču štampača) preračuna se samo.

**Ovo nisu krila.** Peraja ne prave uzgon i ne produžavaju dolet. Pravi let na krilu bio bi druga
letelica — tail-sitter avion sa dva krila raspona ~700 mm, elevonima, dva servo-a i INAV/ArduPilot
umesto Betaflight-a. Glavčina i cevi bi mogle ostati iste; to je zaseban projekat.

---

## Kontroler leta — Pixhawk u trupu

**„Pixhawk 6s" nije model koji postoji.** Realne ploče su **Pixhawk 6C**,
**Pixhawk 6C Mini** i **Pixhawk 6X** (FMU modul + bazna ploča); „6S" se u
oglasima najčešće odnosi na 6-ćelijsku bateriju ili na stari *Pixhawk 2.4.8*.
Pre kupovine na KupujemProdajem traži fotografiju natpisa na kućištu i tačan
model — razlika je 30 mm dužine, a to je ovde razlika između „staje" i „ne staje".

### Koliko mesta zaista ima

Gornji deo trupa ide od **z = 20 mm** (vrh glavčine) do **z = 95 mm** (spoj
nosa), ali nos ima **unutrašnju pregradu na z = 85…87 mm** — palubu koja nosi
GNSS i zatvara čep. Dakle korisna dužina je **65 mm**, u cevi unutrašnjeg
prečnika **69 mm**.

| Ploča | Gabarit | Masa | Staje? |
|---|---|---|---|
| **Pixhawk 6C Mini** | 53,3 × 39 × 16,2 mm | 39 g | **da** — ostaje ~6 mm za kablove na vrhu |
| Pixhawk 6X + mini bazna ploča | 72,8 × 43,4 × 14,2 mm | ~50 g | ne — 73 mm je duže od 65 |
| Pixhawk 6C | 84,8 × 44 × 12,4 mm | 59 g | ne — trup bi morao da se izduži ~30 mm |
| Pixhawk 2.4.8 (najčešći na KP) | 81,5 × 50 × 15,5 mm | 38 g | ne — predugačak i preširok |

Model je zato podešen na **Pixhawk 6C Mini**. Prekidač je u `cad/strelica.py`:

```python
FC = "pixhawk" if WING else "stack"      # "stack" = stari Betaflight stek 30,5 mm
PIX_L, PIX_W, PIX_H = 53.3, 39.0, 16.2   # duž Z, duž Y, duž X
```

Ako ipak nabaviš **punu 6C** ili **2.4.8**, u istom fajlu treba `PIX_L = 84.8`,
`PIX_W = 44.0` i `NOSE_Z0 = 125.0`: trup se izduži na ~404 mm, dobije ~8 g i
oko 3 % otpora, pa procena brzine pada za ~4 km/h. Radi — ali nije potrebno.

### Zašto ploča stoji *uspravno*, a ne vodoravno kao stek

ArduPlane kod tailsitter-a traži da se **`AHRS_ORIENTATION`, kalibracija
akcelerometra i Level trim rade za let kao avion** — horizontalni let je
„normalna" orijentacija tailsitter-a, a visenje na repu je ono što je zarotirano.
Dakle:

- **X osa ploče (strelica) → +Z drona**, ka nosu;
- **„dole" ploče → +X drona**, u trbuh (strana kamere, usisa i šine);
- `AHRS_ORIENTATION = 0` (None), kalibracija akcelerometra sa dronom **položenim
  vodoravno, trbuhom nadole** — ne sa dronom na rampi.

To znači da ploča **ne** leži u ravni XY kao Betaflight stek, nego **uspravno u
cevi**, kao list u knjizi, sa normalom duž X. Tako postavljena, ploča 39 mm
široka i 16 mm visoka sa penom staje bez stiskanja: najdalji ugao ploče je na
**25,5 mm** od ose, najdalji ugao nosača na **32,3 mm**, a unutrašnji zid je na
**34,6 mm**. **Vodoravno (kao stek) ne bi
stajala** — poludijagonala ploče 53,3 × 39 je 33 mm, a to je tačno zid čepa glavčine.

### `nosac_fc` — novi štampani deo, dva lica

![Nosač kontrolera na glavčini](slike/dron_kontroler.png)

*Nosač na glavčini: Pixhawk na −X licu (velika ploča desno), 4-u-1 ESC i VTX na
+X licu (dve manje ploče levo), stopa u obliku H na 4 umetka glavčine.*


Prvo sam probao očigledno: ESC ostaje ravno na dnu kao do sada, a kontroler
iznad njega. Ne ide — ravan ESC sa kondenzatorima troši 7 mm, pa od 65 mm
ostaje 5 mm za ploču dugu 53,3 mm plus kablove. **Zato ESC ide na drugo lice
nosača**, a kontroler dobija celu dužinu.

Nosač se štampa **stojeći na stopi**, bez podrške:

| Lice | Šta nosi |
|---|---|
| **−X (ka nebu u krstarenju)** | pena 3 mm + **Pixhawk 6C Mini**, bočni obod, donji graničnik |
| **+X (trbuh, strana usisa)** | **4-u-1 ESC** uspravno (z = 28…58) i **VTX 20×20** (z = 62…82) |

- **stopa u obliku H** se pritegne **4× M3×8** na ista 4 umetka M3 30,5 × 30,5 mm
  u glavčini na kojima je stajao stek — nijedna nova rupa, nijedan novi umetak;
- stopa je H a ne puna ploča baš zato da **kablovi motora prođu oko nje** u glavčinu;
- ni kontroler ni ESC se **ne pritežu vijcima**: drže ih pena i **tri vezice**
  koje prolaze kroz kanale u ploči i obuhvataju oba lica. ArduPilot izričito
  traži prigušenu vezu, a raspored rupa nije isti na svim izvedbama ploča;
- **dva otvora ⌀9 mm** kroz ploču (z = 60 i 71 mm) puštaju vazduh iz usisa na +X
  (z = 47 mm) sa jednog lica na drugo;
- **ESC i VTX su oba pred usisom** — dva najtoplija dela dobijaju prvi hladan vazduh.

![Nosač sa strane](slike/dron_kontroler_bok.png)

*Isti nosač sa strane: desno kontroler preko cele visine, levo ESC (dole) i VTX
(gore), a pri dnu stopa u obliku H sa dve od četiri rupe M3.*

Trolisna antena 5,8 GHz je pomerena **4 mm dublje ka −X** (`ANT_X = -9.0`) da ne
dira ploču kontrolera. Sve ostalo u trupu je ostalo gde je bilo — nos, rep,
glavčina, krakovi, krilo, baterija i rampa se **ne menjaju**.

### Šta se promenilo u brojevima

Pixhawk nije „isto, samo druga ploča" — nosi 60 g više i nosi ih **u nosu**:

| | Stek 30,5 mm | **Pixhawk 6C Mini** |
|---|---|---|
| kontroler + ESC + napajanje | 24 g (sve u jednom) | 39,2 + 13 + 15 + 4 pene = **71,2 g** |
| `nosac_fc` (štampan) | — | **12,2 g** |
| masa štampanih delova | 531 g | **543 g** |
| **poletna masa** | 1045 g | **1105 g** (+60 g, +5,7 %) |
| opterećenje krila | 232 g/dm² | **246 g/dm²** |
| brzina prevlačenja | 68 km/h | **70 km/h** |
| potisak / masa u lebdenju | 4,6 | **4,3** |
| težište (z) | −46,1 mm | **−41,5 mm** — 4,6 mm ka nosu |
| rezerva stabilnosti | 21,2 % tetive | **26,3 % tetive** |
| procena max (5×4,8 / 5×6,5) | 238 / 319 km/h | **238 / 319 km/h** — nepromenjeno |
| autonomija u krstarenju | 18–22 min | **17–21 min** |

**Zašto maksimalna brzina nije pala.** Na 238 km/h dron leti na ~1° napadnog ugla i
koeficijent uzgona krila je 0,09 — indukovani otpor je tada praktično nula, pa 60 g
više ne menja ništa merljivo. Granica je **korak elise** (5×4,8), a sa 5×6,5
**snaga**. Masa se vidi na prevlačenju, u lebdenju i u autonomiji, ne na vrhu.

**Rezerva stabilnosti je skočila sa 21 na 26 % tetive**, jer je masa otišla ka nosu.
To je *stabilnije*, ali i tromije u propinjanju, i elevon mora stalno da nosi malo
više. Ako hoćeš nazad na ~20 %, u `cad/strelica.py` ide `WING_LE = -32.0` (krilo 6 mm
ka nosu, pa i neutralna tačka ide za njim) i ponovo `--check`. Nije obavezno —
26 % je sigurno, samo manje okretno.

### Šta Pixhawk traži, a stek nije tražio

1. **4-u-1 ESC 6S, 45 A** sa **DShot** i **telemetrijom** (BLHeli_32 ili AM32),
   30,5 × 30,5 mm — isti gabarit kao i do sada.
2. **Naponski modul** (power module) između baterije i ESC-a, jer Pixhawk ne meri
   struju sam: *Holybro PM02* (do 120 A) ili *PM06*. Ide u donji trup, uz bateriju.
3. **GNSS sa kompasom** na UART. Ploča ima interni kompas, ali je 60 mm od vodova
   koji nose do 90 A, pa interni kompas ovde ne vredi ništa. Keramička aktivna
   antena u nosu ostaje; modul pod njom treba da ima **QMC5883L ili IST8310**, i
   `COMPASS_USE = 1` samo za eksterni.
4. **ELRS prijemnik ide na CRSF preko UART-a** (`SERIALx_PROTOCOL = 23`), ne na SBUS.

### RPM filter kad nema Betaflight-a

Ovaj dron ga **mora** imati: prva sopstvena frekvencija štampanog kraka je
410–460 Hz, a motor na 35 000 o/min daje 583 Hz. Razmak je mali, i bez filtra
žiroskop vidi strukturu, ne vazduh. Na ArduPilot-u se to ne radi „RPM filterom"
nego **harmonijskim notch filtrom koji se hrani iz ESC telemetrije**:

| Parametar | Vrednost |
|---|---|
| `INS_HNTCH_ENABLE` | 1 |
| `INS_HNTCH_MODE` | **3** — ESC telemetrija |
| `INS_HNTCH_REF` | **1** |
| `INS_HNTCH_FREQ` | najniža očekivana frekvencija motora (npr. 80–100 Hz) |
| `INS_HNTCH_BW` | ~40 |
| `INS_HNTCH_HMNCS` | 3 (prvi i drugi harmonik) |
| `INS_HNTCH_OPTS` | 2 (po motoru, ako ploča daje sva 4 kanala) |
| telemetrijska žica ESC-a | na UART, `SERIALx_PROTOCOL = 16`, osvežavanje 10 Hz |

Alternativa je **bidirekcioni DShot** (`SERVO_DSHOT_ESC`, `SERVO_BLH_BDMASK`),
koji daje osvežavanje na frekvenciji petlje umesto 10 Hz — ali traži slobodne,
nedeljene DMA kanale na tim izlazima, a to nije na svakoj izvedbi ploče.
Telemetrijska žica radi uvek i ovde je dovoljna.

### Jedna mera koju moraš da proveriš sa pločom u ruci

Otvor za USB/SD u trupu je parametar, ne pretpostavka: `USB_ANG = 270`,
`USB_Z = 38`. Kod 6C Mini konektori su na **donjoj (−Z) ivici** ploče, a ploča
počinje na z = 26 mm — pa kad je ploča pred tobom, izmeri gde tačno pada USB i
SD čitač i pomeri `USB_Z` i `USB_ANG`. To je jedina mera u projektu koju nisam
mogao da potvrdim bez te konkretne ploče.

---

## Elektrika: konektor i punjenje na dnu

Repna ploča na dnu drona nosi dva gnezda, pa se dron **puni i proverava zatvoren**, dok stoji na
rampi:

```
baterija 6S ─ XT60 (unutra) ─ kondenzator 1000 µF/35 V ─ 4-u-1 ESC ─ 4× motor
                   │
                   ├── XT60 na dnu   → punjenje punom strujom, merenje napona
                   └── JST-XH 7-pin na dnu → balans punjenje i provera ćelija
```

* **XT60 na dnu** je glavni port: paralelno na vod baterije.
* **JST-XH gnezdo** je balans vod svih ćelija.
* **Unutrašnji XT60** između baterije i ESC-a je ujedno rastavljač za transport — izvuče se kad
  se skine rep i dron je mrtav.
* **`kapica_porta`** (TPU ili ASA) zatvara XT60 port u letu, zbog prašine i vode.

> **Pažnja:** dok je unutrašnji XT60 spojen, port na dnu je pod naponom (kontakti su utonuli,
> ali su živi). Elise skidaj pre svakog rada na dronu. LiPo nikad ne puni bez nadzora.

Signali: ELRS prijemnik → FC (CRSF preko UART-a) → ESC (DShot600). GPS u nosu na svoj UART,
kamera → VTX, OSD preko FC-a, SMA antena izlazi na −X strani trupa.

Hlađenje: vazduh ulazi kroz 4 proreza 16×3,5 mm na +X strani gornjeg trupa, prolazi preko
FC/ESC steka i izlazi kroz repni otvor ⌀40 mm pored ploče konektora (izlaz ~295 mm² > ulaz ~208 mm²).

---

## Montaža

Nema cevi, nema bušenja, nema šablona. Sve je štampano i sve se spaja vijcima u
mesingane umetke. Redosled je važan samo na dva mesta: **umetci idu pre svega
ostalog**, a **ramenjača ulazi u trup pre nego što se trup zatvori**.

### 1. Mesingani umetci — 31 komad M3

Lemilica na **220 °C** (ASA prima umetak lakše od PETG-a), ravan vrh, pritisni
polako i stani kada je lice umetka u ravni sa zidom. Rupe su ⌀4,0 mm, dubina 6 mm.

| Deo | Umetaka | Gde |
|---|---|---|
| `glavcina` | 11 | **4 za nosač kontrolera (30,5 mm)**, 3+3 za spojeve trupa (gore i dole), 1 za klizač A |
| `krak_*` | 2 svaki (8) | u čep kraka, dostupni odozdo kroz glavčinu |
| `nos` | 3 | spoj nosa sa gornjim trupom |
| `trup_gornji` | 2 | nosač antene na −X strani |
| `trup_donji` | 1 | klizač B |
| `rep` | 2 | ploča konektora |
| `ramenjaca` | 4 | 2 po krilu, ulaz sa trbuha |

Umetke u krak utisni **pre** nego što kraku priđeš bilo čime drugim — posle je
unutrašnjost čepa nedostupna.

### 2. Krakovi na glavčinu

Čep kraka ulazi u ležište glavčine **sa strane**, uz zazor 0,15 mm po svakoj
površini — ide prstima, bez čekića. Kada je naslonjen do dna, odozdo kroz
glavčinu idu **2× M3×12** (glava u upustu ⌀6,6 mm, dubina 2,4 mm) u umetke u čepu.
Zatvori na ~1,2 Nm; ASA ne voli više.

Motore pričvrsti **4× M3×8** po motoru odozdo u gondolu. Vijci se dohvataju
odvijačem kroz otvore u dnu gondole. Žice motora idu kanalom na strani kraka
(izlaz na 94–100 mm od ose) do glavčine.

> Svaki krak je **identičan deo** (33,9 g, ~2 h štampe). Drži jedan rezervni:
> posle udarca menja se samo krak, za pet minuta, sa dva vijka.

### 3. Nos: GNSS i kamera

1. Iseci **42×42 mm** EMI bakarne trake, nalepi na ravan džep u nosu i zagladi.
   To je masa za keramički patch — manja je od 7×7 cm koje prodavac traži, pa
   računaj ~1,5 dB manje pojačanje (vidi odeljak o antenama).
2. Patch 28×28 mm nalegne na traku, nagnut **50°** — dvostrano lepljiva traka ili
   kap silikona.
3. u.FL kabl provuci kroz prolaz ⌀8 mm iza ležišta, ka GNSS modulu na palubi.
4. Kamera u ležište na nagnutoj facetici, **2× M2×8** bočno.

### 4. Antene (detaljno u odeljku „Antene")

1. Namotaj 5,8 GHz cloverleaf na `kalup_antene_58`: žica 0,8 mm (0,5 mm²),
   tri petlje po 51,7 mm.
2. Zalemi na RG178, grlić zalij termobužirom 2 mm.
3. Nosač `nosac_antene` pričvrsti **2× M3×8** u umetke na −X strani gornjeg trupa;
   koaks izlazi kroz rupu ⌀4,4 mm u nosaču ka VTX-u.
4. Dve flat PCB 2,4 GHz antene nalepi na ravna ležišta 14×46 mm na **60°** i
   **300°** (120° jedna od druge) i poveži na oba u.FL ulaza ELRS prijemnika.

U trupu nema nijedne SMA rupe — nema ni otpora ni mesta gde antena može da se slomi.

### 5. Elektronika (Strelica-K, Pixhawk 6C Mini)

Nosač ulazi prazan i puni se **van trupa**, pa ceo sklop ulazi odjednom.

1. `nosac_fc` na 4 stubića glavčine, **4× M3×8** u umetke, ~1,2 Nm. Ne više — ASA.
2. Na **+X lice** nosača: **pena 1 mm**, pa **4-u-1 ESC** uspravno u ležaj
   (z = 28…58 mm), komponentama od ploče. Kondenzator **1000 µF direktno na
   ulaz ESC-a**, što kraćim nogama.
3. **VTX 20×20** na distancere iznad ESC-a (z = 62…82 mm), isto na +X licu.
4. Na **−X lice**: **pena 3 mm**, pa **Pixhawk** —
   **strelica ploče ka +Z (nos)**, **„dole" ploče ka +X (trbuh)**.
5. **Tri vezice** kroz kanale u ploči (z ≈ 32, 54 i 73 mm). Svaka obuhvata oba
   lica: na +X drži ESC ili VTX, na −X kontroler. Zategnuti tek toliko da pena
   bude blago stisnuta, ne spljoštena.
6. **Naponski modul** u donji trup, u vod između XT60 i ESC-a; signalni kabl
   gore do `POWER1` na Pixhawk-u.
7. **GNSS + kompas** na palubu nosa, UART na `GPS1`; keramička antena na u.FL.
   ELRS prijemnik uz zid na −Y, na `RC` ulaz, što dalje od VTX-a.
8. Motorski kablovi idu **oko H-stope** nosača, ne kroz nju.

Kablovski snop kroz čep glavčine ide **pre** zatvaranja trupa — posle se ne može
provući bez skidanja nosača.

Za Strelicu-Q (`FC = "stack"`) ostaje staro: ESC na stubiće glavčine,
kondenzator na ulaz, FC iznad njega **strelicom ka +X**, VTX na vrh.

### 6. Ramenjača i krila (samo Strelica-K)

1. `ramenjaca` (14,4 g) uđe kroz tunel u donjem trupu i izađe sa obe strane —
   ulazi **pre nego što se trup zatvori** i pre baterije. Leži 14 mm nad gornjom
   stranom baterije.
2. Krilo navuci na ramenjaču; sedlo u korenu prati ⌀72 mm trupa.
   Pričvrsti **2× M3×16** sa trbuha (upusti ⌀6,4 mm), na 48 i 78 mm od ose.
3. **Servo** MG90S ubaci u prolazni džep na trbuhu krila (y = 104 mm), kabl kroz
   žleb u ramenjači ka FC-u.
4. `kapak_servo` preko servoa, **2× M2,5×8** samoureznih — kapak je poseban deo
   upravo zato da trbuh krila ostane ravan za štampu.
5. **Elevon** nasloni tako da se ušice uklope u proreze krila i provuci
   **šipku od filamenta 1,75 mm, dužine ~150 mm**, kroz sve tri stanice šarke.
   Krajeve zagrej i spljoska — šipka tako ne može da izađe.
6. Šipka komandnog roga (ø 1 mm čelik) ide kanalom od servoa do roga na elevonu
   (y = 134 mm). Centriraj elevon na 0° pre nego što stegneš rog.

Zazor diska elise do krila je **8,2 mm** na −X strani i **14,0 mm** na +X — ne
podmeći ništa ispod krila i ne koristi elise veće od 5 inča.

### 7. Rep, zatvaranje, klizači

1. Zalemi ugradni XT60 paralelno na vod baterije i JST-XH na balans vod, pa ploču
   pričvrsti **2× M3×10** iz dna repa.
2. Gornji trup na glavčinu (**3× M3×10**), nos na gornji trup (**3× M3×10**),
   donji trup na glavčinu (**3× M3×10**).
3. Rep ide bajonetom: nasloni i okreni **25°** dok zub ne upadne.
4. Klizači: **M3×12** u trup — `klizac_A/B` za profil 2020 ili `klizac_din_A/B`
   za DIN šinu TS35.

Nogu nema: **stabilizatori na repu su štampani u komadu sa repom** i oni nose dron
pri sletanju (i drže ga na rampi).

Baterija: paket do **45×38 mm** poprečno (dijagonala ≤ 64 mm) i do **95 mm** dužine. Pena 3 mm
ispod i iznad drži paket i daje pritisak koji blokira bajonet repa.

---

## Rampa

Dron stoji na repu, dva klizača vode ga po šini, graničnik nosi težinu do poletanja. Ugao se bira
vijkom M6 kroz jednu od pet rupa u zglobu: 0 / 45 / 60 / 75 / 90°. Dron pređe ~700 mm šine i
napušta je na ~8–9 m/s.

| Pozicija | Komad | Veza |
|---|---|---|
| Šina | 2020 profil, 800 mm | klizači u prorezu 6 mm |
| Osnova | 2020, 600 mm + 400 mm (T) | štampani zglob spaja oba |
| Zglob | štampan, osa M8×60 | obrazi 8 mm, M6×60 za blokadu ugla |
| Stopa šine | štampana | obuhvata donji kraj šine, 2× M5 |
| Graničnik | štampan | 2× M5 T-matica u bočni prorez šine |
| Kape profila | 3× štampane | usica za šator-klin |

Provereno u modelu: elise su 180 mm (45°) do 313 mm (90°) iznad tla, a najmanji zazor elise prema
rampi je 10,4 mm na svim uglovima.

### DIN šina — da, radi, uz jedan uslov

Za klasičnu DIN šinu TS35 postoje posebni delovi: `klizac_din_A/B` (obuhvataju obe flanše šine) i
`rampa_granicnik_din` (nakači se na šinu kao redna stezaljka, blokira samonarezujućim M3).
Klizači koriste **isti M3 umetak u trupu** kao i klizači za 2020, pa dron bez izmene ide na obe
rampe.

**Uslov:** TS35 od 1 mm čelika je previše elastična da na 800 mm bude nosač sama za sebe.
Pričvrsti je po celoj dužini na 2020 profil (M5 T-matice na 150 mm) ili na drvenu letvu 30×50 mm —
tako je rampa i jeftinija i kruća od varijante samo sa profilom. Ako baš hoćeš samostalnu šinu,
uzmi duboku DIN 46277-3 (35×15) i skrati je na ≤ 600 mm.

Flanše šine su u ravni 43 mm od ose drona — ista geometrija kao prorez 2020 profila, pa su zazori
elisa isti ili bolji (DIN šina na profilu odmiče dron još 7,5 mm od rampe). Graničnik se po DIN
šini pomera rukom, bez odvijanja.

**Pre svakog lansiranja:** rampa ankerisana, graničnik zategnut, ugao zaključan, elise slobodne,
nos u pravcu bez prepreka 50 m.

---

## Podešavanje

### Strelica-K (sa krilom) — ArduPlane ili INAV

**Betaflight ne ume prelaz iz visenja u krstarenje i ne zna za elevone.** Za
varijantu sa krilom treba:

| Stavka | Vrednost |
|---|---|
| Ploča | **Pixhawk 6C Mini**, uspravno u trupu, strelica ka nosu |
| Softver | **ArduPlane 4.5+**, `Q_FRAME_CLASS = 10` (Tailsitter) |
| Tip | `Q_TAILSIT_ENABLE = 1`, vektorisan potisak isključen (nema nagibnih motora) |
| Orijentacija | `AHRS_ORIENTATION = 0` (None) — **kalibracija i Level trim se rade u položaju za horizontalni let**, dron vodoravno, trbuhom nadole |
| Mikser motora | `Q_TAILSIT_MOTMX = 15` (sva 4 motora rade i u avionskom režimu) |
| Pomoć krila u letu | `Q_ASSIST_SPEED = 19` m/s, `Q_ASSIST_ANGLE = 30` |
| Filter vibracija | `INS_HNTCH_MODE = 3`, `INS_HNTCH_REF = 1` — vidi odeljak „Kontroler leta" |
| Elevoni | `SERVO1_FUNCTION = 77` (elevon levo), `SERVO2_FUNCTION = 78` (elevon desno) |
| Prelaz | `Q_TAILSIT_ANGLE = 45`, `Q_TRANSITION_MS = 3000` |
| Brzina krstarenja | `TRIM_ARSPD_CM = 1900` (68 km/h, najbolja finesa) |
| Prevlačenje | `ARSPD_FBW_MIN = 21` m/s (sa rezervom nad 18,9 m/s) |
| Rezerva stabilnosti | 21 % tetive — ako je dron tromo u propinjanju, baterija ide 10 mm naviše |
| Alternativa | **INAV 7+**, mixer `AIRPLANE` + `QUAD X` profil, bez automatskog prelaza |

Servo napajanje ide sa **AJ38 buck 5 V** sa glavnog XT60 — ne sa BEC-a FC-a
(dva servo-a u trzaju vuku do 1,5 A i obaraju 5 V liniju FC-u).

Potisne sipke 1,2 mm idu kanalom u krilu od servo ležišta do roga elevona na
`|y| = 134 mm`. Osovina zgloba je **komad filamenta 1,75 mm**, provučen kroz
tri ušice u krilu i četiri u elevonu.

### Strelica-Q (bez krila) — Betaflight

| Stavka | Vrednost |
|---|---|
| Mixer | Quad X |
| Board align | yaw 0, strelica FC-a ka +X (strana kamere i šine) |
| Smer motora | motori gledaju napred, elise su potisne — **redosled i smer obavezno proveriti u Motors tabu, bez elisa** |
| Protokol | DShot600 |
| Režimi | ANGLE na prvom prekidaču (poletanje sa rampe), ACRO u vazduhu |
| Failsafe | GPS Rescue, 60 m |
| Airmode | uključen |
| Blackbox | 2 kHz, za podešavanje filtera posle prvih letova |

Za autonomni let po tačkama ide INAV ili ArduPilot na istom hardveru; tada telemetrija preko
MAVLink-a radi i sa VVTECH zemaljskom stanicom.

> **Obavezno u oba slučaja:** filter vođen obrtajima motora. Bez Al cevi je prva
> sopstvena frekvencija kraka 410–460 Hz, a motor na 35 000 o/min daje 583 Hz —
> razmak nije velik, pa bez filtra žiroskop vidi strukturu, ne vazduh.
> Na Betaflight-u je to bidirekcioni DShot + RPM filter; na Pixhawk-u
> `INS_HNTCH_MODE = 3` iz ESC telemetrije (tabela u odeljku „Kontroler leta").

### Prvi let

1. Bez elisa: smer motora, kalibracija akcelerometra **u vodoravnom položaju**,
   kalibracija kompasa (dalje od betona i automobila), domet ELRS-a, OSD, GPS fix.
2. Sa elisama, dron vezan: 20 % gasa, slušaj vibracije.
3. Rampa 60°, lebdenje 2 m / 10 s, sletanje na stabilizatore, proveri temperaturu motora.
4. Rampa 75–90°, prolaz pravo gore 50 m, pa horizontalni let i krug.
5. Tek onda brzinski prolazi — u pravcu bez ljudi, sa posmatračem.

---

## Pravila u Srbiji

* **Do 28. 2. 2027.** važi Pravilnik o bespilotnim vazduhoplovima (Sl. glasnik RS 1/2020). I
  Strelica-K (~1045 g) i Strelica-Q (~870 g) su **klasa 2** (500 g – 5 kg): upis u evidenciju
  Direktorata civilnog vazduhoplovstva, osiguranje i odobrenje leta za većinu scenarija.
* **Od 1. 3. 2027.** primenjuju se pravila usklađena sa EU 2019/947: registracija operatora,
  online obuka i ispit A1/A3, oznaka operatora na dronu. Ovaj dron bez prepravki spada u **A3** —
  minimum 150 m od stambenih, poslovnih i industrijskih zona.
* **Visina** do 120 m, u vidnom polju, dalje od aerodroma, nikad nad skupom ljudi.
* **RATEL:** 5,8 GHz video do **25 mW EIRP**; 2,4 GHz do 10 mW (do 100 mW uz prijavu). Predajnici
  od 600 mW–1,6 W koji se prodaju za FPV **nisu** dozvoljeni — drži izlaz na 25 mW u OSD-u.
* **Masa i granica od 900 g — pročitaj ovo pre nego što naručiš krila.**
  Strelica-Q je ~870 g, dakle **ispod 900 g** (EU klasa C1, A1/A2 scenariji sa obukom).
  **Strelica-K je ~1045 g i tu granicu prelazi** — po EU pravilima ide u A3 bez izuzetka
  (150 m od zona), i ne može dobiti oznaku C1. To je cena krila i treba je znati unapred.
  Ako je C1 uslov, moguće je spustiti masu: krila sa 8 % ispune i zidom 1,0 mm (−18 g),
  rep i nos sa 15 % (−12 g), glavčina sa 20 % (−9 g), baterija 6S 1100 umesto 1300 (−40 g),
  elevoni bez ispune (−6 g) — to je ~1,0 kg, još uvek preko. **Realno: Strelica-K ne ulazi
  u C1.** Ulazi Strelica-Q.

Pravila se menjaju — pre leta proveri aktuelni tekst na sajtu CAD-a i RATEL-a. Ovo je sažetak za
orijentaciju, ne pravni savet.

---

## Menjanje modela

Sve mere su parametri na vrhu `cad/strelica.py`:

| Parametar | Šta menja |
|---|---|
| `R`, `WALL` | poluprečnik i zid trupa |
| `R_MOT` | dijagonala (rastojanje motora od ose) |
| `PROP_D` | prečnik elise (za provere zazora) |
| `MOT_PAT` | raspored vijaka motora |
| `FC` | `"pixhawk"` (Pixhawk 6C Mini na nosaču) ili `"stack"` (Betaflight stek 30,5 mm) |
| `PIX_L`, `PIX_W`, `PIX_H` | gabarit ploče kontrolera (za drugu ploču promeni samo ovo) |
| `PIX_Z0`, `PIX_X1`, `PAD_T` | visina, dubina ležaja i debljina antivibracione pene |
| `ESC_Z0`, `VTX_Z0` | visina 4-u-1 ESC-a i VTX-a na nosaču |
| `ANT_X` | koliko je trolisna antena 5,8 GHz pomerena ka −X |
| `CAM_TAUS` | uglovi nagiba kamere (štampaju se dve varijante nosa) |
| `BATT`, `BATT_Z0` | gabarit i položaj baterije |
| `ARM_ANG` | uglovi krakova (sva četiri u istoj ravni) |
| `SOCK_W`, `SOCK_V`, `SOCK_CLR` | ležište čepa kraka i zazor sklopa |
| `FAIR_C`, `FAIR_T`, `FAIR_TE_T` | tetiva, debljina i izlazna ivica preseka kraka |
| `ROOT_C_K` | korensko zaobljenje kraka (tetiva uz trup / nominalna) |
| `TC_END_Z`, `TC_END_R` | dužina i baza repnog konusa (ugao sužavanja) |
| `WING`, `WING_B`, `WING_C` | da li ima krila, raspon i tetiva |
| `WING_T`, `WING_LE` | relativna debljina i položaj napadne ivice |
| `WING_SPAR_XC`, `WING_SPAR_H` | položaj i visina ramenjače |
| `ELEV_C`, `ELEV_Y` | dubina elevona i raspon po krilu |
| `SERVO`, `SERVO_Y` | gabarit servoa i njegova stanica po rasponu |
| `GNSS_P`, `GNSS_GND`, `GNSS_TILT` | patch, masa i nagib GNSS ležišta |
| `ANT58_LAM`, `ANT24_LAM`, `ANT_WIRE` | talasna dužina i presek žice za kalupe antena |
| `PCB_ANT`, `PCB_Z` | gabarit i visina ležišta flat PCB antena |
| `PROP_PITCH_IN`, `KV`, `CELLS`, `I_MAX` | ulazi za procenu brzine |
| `V_REF`, `ALFA_KRST` | uslov za koji se računa budžet otpora |
| `FIN_R_TIP`, `FIN_T` | raspon i debljina stabilizatora na repu |
| `FIN_Z0`, `FIN_Z1` | gde peraje počinje i gde se oslanja pri sletanju |
| `RAIL_LEN`, `LOCK_ANGLES` | dužina šine i uglovi rampe |
| `DIN_W`, `DIN_DEPTH` | geometrija DIN šine (35×7,5 ili 35×15) |
| `PRINTER` | radni prostor štampača za proveru |

Krila se gase sa `WING = False` — tada se štampa varijanta **Strelica-Q** (bez
`krilo_*`, `elevon_*`, `kapak_servo_*` i `ramenjaca`), a izveštaj i dalje daje
`ucinak_bez_krila` za poređenje.

Posle izmene pokreni `python strelica.py --check` — ako su `sudari_dron` prazni i svi delovi
`staje: true`, model je i dalje ispravan. Izveštaj sadrži i `stabilnost`: centar pritiska i rezervu
sa perajima i bez njih, pa se efekat svake promene `FIN_*` odmah vidi u brojkama.
