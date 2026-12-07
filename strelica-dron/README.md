# STRELICA — brzi FPV dron sa lansirne rampe

Parametarski projekat nosača (airframe) za kompaktan kvadkopter velike brzine, oblika metka,
koji poleće sa repa (tail-sitter) sa šine, i lansirne rampe uz njega. Sve je modelovano u
CadQuery-ju, štampa se na **QIDI Q2C**, a komponente su birane tako da se mogu nabaviti iz Srbije
ili dostavom u Srbiju.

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

| Veličina | Vrednost |
|---|---|
| Dužina (sa nogama) | 355 mm |
| Dijagonala motora | 230 mm |
| Prečnik trupa | 72 mm |
| Raspon preko elisa | 357 mm |
| Elise | 5″ (127 mm), potisne, trokrake |
| Masa štampanih delova | 449 g |
| Poletna masa (6S 1300) | ~950 g |
| Težište | 146 mm od dna repa |
| Potisak / masa | ~6 (2207 1950KV, 6S) |
| Realna brzina u horizontali | 140–165 km/h |
| Rampa | 2020 profil 800 mm ili DIN šina TS35, uglovi 0/45/60/75/90° |

Provere su programske (`python cad/strelica.py --check`): sudari delova, zazori elisa prema svim
delovima i prema rampi, visina elisa iznad tla po uglu rampe, staje li svaki deo na ploču
štampača, masa i težište. Rezultati su u [`izvestaj.json`](izvestaj.json).

---

## Fajlovi

```
strelica-dron/
├── cad/strelica.py      parametarski model (sve mere na jednom mestu)
├── stl/                 20 delova, već okrenutih za štampu
├── step/                STEP po delu + sklopovi (dron, dron na rampi 60°)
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

---

## Štampani delovi (QIDI Q2C, 270×270×256 mm)

Svi delovi staju **ravno** i nijedan ne traži podršku u datoj orijentaciji.
Dizna 0,4 mm, sloj 0,2 mm (0,16 za nos i ploču konektora), 4 perimetra, 5 gornjih/donjih slojeva.

| Deo | Kom | Materijal | Ispuna | Orijentacija | Masa |
|---|---|---|---|---|---|
| `glavcina` | 1 | PETG-CF | 30 % | donji čep na ploči | 86 g |
| `trup_gornji` | 1 | PETG | 20 % | uspravno | 29 g |
| `trup_donji` | 1 | PETG | 20 % | uspravno | 50 g |
| `nos_kamera25` ili `nos_kamera40` | 1 | PETG | 20 % | osnovom na ploči | 52 g |
| `rep` | 1 | PETG | 20 % | suknjom na ploči | 50 g |
| `krak` | 4 | PETG-CF | 25 % | motorskom ravni na ploči | 4× 38 g |
| `noga_tpu` | 4 | TPU 95A | 30 % | na boku | 4× 7 g |
| `ploca_konektora` | 1 | PETG | 60 % | ravno, čep nagore | 6 g |
| `kapica_porta` | 1 | TPU 95A | 40 % | ravno | 2 g |
| `klizac_A`, `klizac_B` | 1+1 | PETG | 100 % | glavom na ploči | 3 g |
| `klizac_din_A`, `klizac_din_B` | 1+1 | PETG | 100 % | na boku | 9 g |
| `sablon_busenje` | 1 | PETG | 15 % | ravno | — |
| `rampa_zglob` | 1 | PETG | 40 % | ravno | — |
| `rampa_stopa` | 1 | PETG | 40 % | bokom na ploči | — |
| `rampa_granicnik` | 1 | PETG | 40 % | sedlom uspravno | — |
| `rampa_granicnik_din` | 1 | PETG | 40 % | kandžama na ploči, **sa brim-om** | — |
| `rampa_kapa_profila` | 3 | PETG | 25 % | ravno | — |

Štampaju se **ili** klizači za 2020 **ili** klizači za DIN šinu (isti M3 umetak u trupu), i
odgovarajući graničnik.

| Materijal | Dizna | Ploča | Napomena |
|---|---|---|---|
| PETG | 235–245 °C | 80 °C | hlađenje 40–60 % |
| PETG-CF | 250–260 °C | 80 °C | **otvrdnuta dizna obavezna** |
| TPU 95A | 225–235 °C | 50 °C | 20 mm/s, retrakcija ~1 mm |

**PLA ne koristiti** — na suncu u autu se deformiše. ASA/PA-CF bi bio bolji materijal, ali Q2C
nema grejanu komoru pa bi se veliki delovi uvijali; PETG-CF je najbolji kompromis.

---

## Kupovina — gde se šta nabavlja (provereno 7. 12. 2026.)

### Prvo: sajtovi koje si pomenuo

| Sajt | Stanje |
|---|---|
| `elektromodel.rs`, `elektromodil.rs`, `elektro-model.rs` | **ne postoje** (nema DNS zapisa) |
| `elektroleum.rs` | **postoji**, ali je blokirao pristup iz ove sesije (Cloudflare 403). Ima kategoriju „elektronske komponente, moduli i učila" — **proveri ga ručno iz Srbije**, nisam mogao da vidim nijedan artikal ni cenu |
| `elektroleum.com` | postoji, vraća 429 (nedostupan) |
| `kamel.rs`, `mcelektronik.com`, `modelarstvo.rs`, `rc-srbija.rs` | ne postoje |
| `comet.rs` | radi; katalog je JS-only pa cene nisu čitljive. „DIN-Rail" kod njih su **redne kleme, ne šina** |
| `mikroprinc.com` | **radi odlično** — XT60, XT30, JST, silikonski kabl |
| `droncentar.rs` (Dron Centar, Venizelosova 11, Novi Sad) | radi, **navodi FPV kategorije** (motori, regulatori, kontrola leta, kamere, video, antene, baterije) ali bez ijednog proizvoda i cene; webshop `prodajadronova.com` je „u izradi". **Jedini srpski poslovni subjekt koji tvrdi da ima FPV delove — vredi ih pozvati** |

### Zaključak nabavke

**U Srbiji ne postoji specijalizovana FPV prodavnica.** FPV elektronika (motori, ESC, FC, elise,
6S LiPo, VTX, ELRS) ide iz EU ili sa KupujemProdajem. Odlično su pokriveni: **punjači, filament,
2020 profil i T-matice, mesingani umeci, vijci, XT60/XT30 konektori**.

### Pogon — i zašto A2212 2450KV nije dobar izbor

Motor iz oglasa koji si poslao (A2212, 2450 KV) **ne odgovara ovom dronu**:

* masa ~55–60 g po motoru umesto 32 g — četiri komada su +100 g na dron;
* osovina 3,17 mm sa adapterom, a ne M5 navoj koji traži 5″ elisa;
* raspored vijaka 16×19 mm, nosač na kraku je 16×16 mm;
* klasa 2212 je pravljena za elise 8–10″ na 2–3S. Na 4S sa 5″ elisom išao bi ka 36 000 o/min,
  izvan radnog opsega — realna šansa da se zvono i ležajevi raspadnu;
* sa 5″ elisom na 3S daje ~350–450 g po motoru → potisak/masa ≈ 1,6, a treba ≥ 5.

**KV koji si naveo je tačan — samo klasa motora nije.** 2450 KV je tipičan KV za 5″ na 4S.
Traži motor klase **2207 ili 2306**:

| Varijanta | Motor (4 kom) | Baterija | Elisa | Potisak/kom | P/M |
|---|---|---|---|---|---|
| **A — preporuka** | 2207, 1950–2050 KV | 6S 1300–1500 | 5×4,8×3 | ~1500 g | ~6,3 |
| B — jeftinije | 2306/2207, 2400–2500 KV | 4S 1500–1800 | 5×4,3×3 | ~1250 g | ~5,4 |
| C — maksimum | 2806,5, 1300–1500 KV | 6S 1800 | 5×5×3 | ~1900 g | ~6,5 (+60 g, ESC 60 A) |

Ako baš hoćeš da probaš motore koje već imaš: u `cad/strelica.py` promeni `MOT_PAT` sa `16.0` na
raspored tvog motora i ponovo štampaj krakove — ali očekuj dron koji jedva leti.

**Realna brzina:** elisa 5×4,8″ na 6S i 2050 KV vrti ~27 000 o/min → teorijska brzina koraka
≈ 198 km/h, u praksi 70–80 % toga: **140–165 km/h**. Za 300 km/h treba elisa mnogo većeg koraka,
8S i drugačiji trup — to je drugi dron.

### Spisak sa izvorima

Cene su viđene 7. 12. 2026. i menjaju se. „EU" znači dostava u Srbiju uz carinu i PDV.

#### Pogon i elektronika — EU (nema u Srbiji)

| Komponenta | Predlog | Cena | Link |
|---|---|---|---|
| Motor 2207 (4×) | DeepSpace Pulsar 2207 2150KV | 18,62 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/deepspace-pulsar-2207-2150kv-fpv-motor-4s-6s-15206.html) |
| Motor 2207 (alternativa) | Axisflying AE2207 V2 1960KV | 18,90 € | [fpv24](https://www.fpv24.com/en/axisflying/axisflying-ae2207-v2-1960kv-fpv-motor) |
| ESC 4-u-1 | Flywoo GOKU G55M 55A AM32 30×30 | 45,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/goku-g55m-55a-am32-30x30-esc-by-flywoo-13512.html) |
| FC | AxisFlying ECO F405 8S, 30,5×30,5, baro | 39,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/eco-f405-8s-flight-controller-by-axisflying-14751.html) |
| FC+ESC u jednom | Aikon F405 60A stack 30×30 | 71,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/f405-60a-30x30-blhelis-stack-by-aikon-14001.html) |
| Elise 5″ | HQProp ETHIX P3 5.1×3×3 (set 4) | 2,99 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/hqprop-ethix-p3-peanut-butter-jelly-51x3x3-pc-2x-cw-2xccw-6886.html) |
| Baterija 6S 1500 | CNHL Black Series V2.0 130C XT60 | 33,06 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/cnhl-black-series-v20-1500mah-6s-130c-13281.html) |
| Baterija 6S 1300 | CNHL Black Series 1300 XT60 | 28,90 € | [fpv24](https://www.fpv24.com/en/cnhl-china-hobby-line/cnhl-lipo-battery-black-series-1300mah-222v-100c-6s-xt60-plug) |
| Kamera | Caddx Ratel 2 Micro (19 mm) | 36,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/caddx-ratel-2-micro-fpv-camera-7309-80593.html) |
| VTX 25 mW | BetaFPV Air VTX 5,8 GHz analog | 14,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/betafpv-air-vtx-25mw-analog-video-transmitter-16157.html) |
| Antena | Menace Thrasher RHCP SMA | 9,80 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/menace-thrasher-rhcp-antenna-58ghz-menace-rc-4387.html) |
| GPS | Mad StarNav-M10 K12+ (sa kompasom) | 15,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/mad-starnav-m10-fpv-drone-gps-module-16647.html) |
| Prijemnik | RadioMaster XR2 Nano ELRS 2,4 G | 11,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/xr2-nano-expresslrs-24g-receiver-by-radiomaster-13706.html) |
| Zujalica | VIFLY Finder Mini | 12,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/vifly-finder-mini-7589.html) |
| JST-XH **7-pin** (balans 6S) | XHP-7 kućište / B7B-XH-A header | — | [TME](https://www.tme.eu/rs/en/details/xhp-7/raster-signal-connectors-2-50mm/jst/) |
| Kabl 14 AWG + XT60 | ETHIX Quad-Builder Cable Set | 17,90 € | [drone-fpv-racer](https://www.drone-fpv-racer.com/en/ethix-quad-builder-cable-set-4138.html) |

> **Pažnja — LiPo iz EU:** mnoge prodavnice ne šalju LiPo baterije poštom van EU (UN3480/3481).
> Proveri pre naručivanja; srpska opcija može ispasti praktičnija iako je skuplja.

#### Srbija

| Komponenta | Gde | Cena | Link |
|---|---|---|---|
| XT60 par (M+F) | Mikroprinc | 156 RSD | [mikroprinc](https://www.mikroprinc.com/sr/proizvod/xt60-2-pol-mf-par) |
| XT30 par | Mikroprinc | 180 RSD | [mikroprinc](https://www.mikroprinc.com/sr/proizvod/xt30-2-pol-mf-par) |
| Silikonski kabl 1,5 mm² | Mikroprinc | 144 RSD | [mikroprinc](https://www.mikroprinc.com/sr/proizvod/kabl-silikonski-1x15mm2-crveni) |
| Punjač 6S | ToolKit M6D V3, Beograd | 8.500 din | [KP](https://www.kupujemprodajem.com/sport-i-razonoda/dronovi-oprema-i-delovi/toolkit-m6d-v3-punjac-balanser-za-fpv-baterije-fpv-charger/oglas/168242510) |
| Punjač jeftinije | iMax B6, Beograd | 2.890 din | [KP](https://www.kupujemprodajem.com/sport-i-razonoda/r-c-uredjaji-i-modelarstvo/imax-b6-pametni-punjac-baterija-lion-lipo-life-pb-nicd-nimh/oglas/170016961) |
| Daljinski | RadioMaster T8L, Beograd | 6.500 din | [KP](https://www.kupujemprodajem.com/sport-i-razonoda/dronovi-oprema-i-delovi/fpv-kontroler-dzojstik-dron-radio-master-t8l-radiomaster/oglas/172462529) |
| Baterija 6S 1300 | SUNPADOW 120C, Kruševac | 60 € | [KP](https://www.kupujemprodajem.com/sport-i-razonoda/r-c-uredjaji-i-modelarstvo/sunpadow-6s-lipo-battery-22-2v-120c-1300mah/oglas/194460765) |
| PETG 1 kg | Creality Spool-Free, Gigatron | 1.599 RSD | [gigatron](https://www.gigatron.rs/proizvod/creality-cr-petg-green-6977905742431) |
| PETG 1 kg (bolji) | Polymaker, filamenti.rs | 2.550 RSD | [filamenti.rs](https://filamenti.rs/product/polymaker-petg-black/) |
| TPU 95A 0,75 kg | PolyFlex TPU95, filamenti.rs | 3.800 RSD | [filamenti.rs](https://filamenti.rs/product/polyflex-tpu95-black-075kg/) |
| PETG-CF 1 kg | SUNLU PETG CF, Novi Sad | 2.500 din | [KP](https://www.kupujemprodajem.com/kompjuteri-desktop/3d-stampaci-filamenti/sunlu-petg-cf-black-1kg-1-75mm/oglas/195498538) |
| 2020 V-slot profil | Užice | 1.180 din | [KP](https://www.kupujemprodajem.com/industrijska-oprema/cnc-masine-delovi-i-oprema/v-slot-aluminijumski-profil-2020-crni/oglas/150493570) |
| T-matica M5 za 2020 | Beograd | 15–25 din/kom | [KP](https://www.kupujemprodajem.com/kompjuteri-desktop/3d-stampaci-i-skeneri-delovi-i-oprema/zakretna-matica-za-aluminijumske-2020-profile/oglas/121756327) |
| M3 mesingani umetak | Beograd / Novi Sad | 25 din/kom | [KP](https://www.kupujemprodajem.com/kompjuteri-desktop/3d-stampaci-i-skeneri-delovi-i-oprema/mesingani-umetak-utisna-matica-m3-m4-m5-6-10mm-mlt/oglas/151105953) |
| Vijci M2/M3 set | Novi Sad | 650 din | [KP](https://www.kupujemprodajem.com/alati-i-orudja/srafovska-roba/vijak-m2-4mm-6mm-8mm-10mm-20mm-25mm-30mm-sraf-m3/oglas/92460478) |
| Al kvadratna cev 10×10×1 | Neotehnika, Novi Sad — **telefonom**, 021/47-21-764 | po ponudi | [aluminijum.rs](https://aluminijum.rs/cevi-okrugle-pravougaone-kvadratne/) |
| DIN šina TS35 | elektro-veleprodaje (Elektromaterijal NS 021/524-552, Schrack) — nemaju online cene | po ponudi | — |
| DIN šina sa cenom | TME: 35×7,5 ~1,64 $/m, 35×15 ~3,92 $/m | — | [TME](https://www.tme.eu/rs/en/details/ts35_7.5-1m/enclosures-din-rails/mfo/din-35-7-5-27-bez-perforacji-1m/) |
| M3×40, nyloc, M6×60, M8×60 | svaka šrafovska roba / gvožđara | — | — |

> **Jedan prodavac na KP (Beograd/Zvezdara) rasprodaje FPV opremu** u kompletima: motori 20 €,
> FC/ESC/AIO 15 €, GPS/zujalice 25 €, kamere+VTX 35 €, antene 15 €. Bez specifikacija, ali je
> najjeftiniji put do kompletnog builda u Srbiji — vredi ga pitati šta tačno ima.

### Dve tehničke ispravke iz nabavke

1. **14 AWG = 2,5 mm².** Mikroprinc ima najviše 1,5 mm² (≈16 AWG), što na 6S/60 A glavnom vodu
   nije dovoljno. Kupi komplet kablova iz EU ili udvoj 1,5 mm².
2. **Balans konektor 6S je JST-XH 7-pin** (6 ćelija + zajednička), ne 6-pin. Mikroprinc ima do
   4-pin, 7-pin je na TME.
3. **Ugradni (panel) XT60 nije nađen ni u Srbiji ni u EU FPV prodavnicama.** Zato je otvor u
   `ploca_konektora` napravljen po meri **običnog XT60 ženskog** (16,4 × 8,6 mm): utisne se
   iznutra i zaliva epoksidom. Ako nađeš Amass XT60-F panel verziju (AliExpress), ide direktno.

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
* **`kapica_porta`** (TPU) zatvara XT60 port u letu, zbog prašine i vode.

> **Pažnja:** dok je unutrašnji XT60 spojen, port na dnu je pod naponom (kontakti su utonuli,
> ali su živi). Elise skidaj pre svakog rada na dronu. LiPo nikad ne puni bez nadzora.

Signali: ELRS prijemnik → FC (CRSF preko UART-a) → ESC (DShot600). GPS u nosu na svoj UART,
kamera → VTX, OSD preko FC-a, SMA antena izlazi na −X strani trupa.

Hlađenje: vazduh ulazi kroz 4 proreza 16×3,5 mm na +X strani gornjeg trupa, prolazi preko
FC/ESC steka i izlazi kroz repni otvor ⌀40 mm pored ploče konektora (izlaz ~295 mm² > ulaz ~208 mm²).

---

## Montaža

1. **Umetci.** Lemilicom na 230 °C utisni M3 mesingane umetke u rupe ⌀4,0 mm: 4 u glavčinu (stek),
   6 u spojeve trupa, 1 za klizač A, 1 za klizač B, 4 u rep (noge), 2 u rep (ploča konektora).
2. **Cevi.** Dve Al cevi 10×10×1 mm, dužine 200 mm, izbuši po šablonu `sablon_busenje`
   (⌀3,2 mm: jedna na sredini, dve na ±46 mm). Buši sporo, cev stegnuta u stegi.
3. **Glavčina.** Provuci cev A kroz kanal na +8 mm, cev B kroz kanal na −6 mm, stegni centralnim
   M3×40 sa nylock navrtkom.
4. **Krakovi.** Svaki krak navuci na kraj cevi do glavčine, pričvrsti M3×16 kroz cev (glava u
   upustu, navrtka u šestougaonom ležištu). Motore pričvrsti M3×8; vijci se dohvataju odvijačem
   kroz rupe u gondoli.
5. **Elektronika.** ESC na stubiće steka (gumeni prsteni), kondenzator na ulaz ESC-a, FC iznad sa
   strelicom ka +X, VTX na vrh. Kamera u ležište nosa, 2× M2×8 bočno.
6. **Repna ploča.** Zalemi XT60 paralelno na vod baterije i JST-XH na balans vod, pa ploču
   pričvrsti sa 2× M3×10 iz dna.
7. **Zatvaranje.** Gornji trup na glavčinu (3× M3×10), nos na gornji trup (3× M3×10), donji trup
   na glavčinu (3× M3×10). Rep ide bajonetom: nasloni i okreni 25° dok zub ne upadne.
8. **Noge i klizači.** 4 TPU noge M3×12 u rep; klizači M3×12 u trup — `klizac_A/B` za 2020 ili
   `klizac_din_A/B` za DIN šinu.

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

## Podešavanje (Betaflight)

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

### Prvi let

1. Bez elisa: smer motora, kalibracija žiroskopa, domet ELRS-a, OSD, GPS fix.
2. Sa elisama, dron vezan: 20 % gasa, slušaj vibracije.
3. Rampa 60°, lebdenje 2 m / 10 s, sletanje na noge, proveri temperaturu motora.
4. Rampa 75–90°, prolaz pravo gore 50 m, pa horizontalni let i krug.
5. Tek onda brzinski prolazi — u pravcu bez ljudi, sa posmatračem.

---

## Pravila u Srbiji

* **Do 28. 2. 2027.** važi Pravilnik o bespilotnim vazduhoplovima (Sl. glasnik RS 1/2020). Dron od
  ~950 g je klasa 2 (500 g – 5 kg): upis u evidenciju Direktorata civilnog vazduhoplovstva,
  osiguranje i odobrenje leta za većinu scenarija.
* **Od 1. 3. 2027.** primenjuju se pravila usklađena sa EU 2019/947: registracija operatora,
  online obuka i ispit A1/A3, oznaka operatora na dronu. Ovaj dron bez prepravki spada u **A3** —
  minimum 150 m od stambenih, poslovnih i industrijskih zona.
* **Visina** do 120 m, u vidnom polju, dalje od aerodroma, nikad nad skupom ljudi.
* **RATEL:** 5,8 GHz video do **25 mW EIRP**; 2,4 GHz do 10 mW (do 100 mW uz prijavu). Predajnici
  od 600 mW–1,6 W koji se prodaju za FPV **nisu** dozvoljeni — drži izlaz na 25 mW u OSD-u.
* Ako ti treba ispod 900 g (klasa C1 po EU pravilima): karbonske cevi 10×10 umesto aluminijumskih
  (−19 g), ispuna krakova 18 % (−16 g) i 4S paket.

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
| `CAM_TAUS` | uglovi nagiba kamere (štampaju se dve varijante nosa) |
| `BATT`, `BATT_Z0` | gabarit i položaj baterije |
| `TUBE`, `TUBE_LEN` | presek i dužina Al cevi |
| `RAIL_LEN`, `LOCK_ANGLES` | dužina šine i uglovi rampe |
| `DIN_W`, `DIN_DEPTH` | geometrija DIN šine (35×7,5 ili 35×15) |
| `PRINTER` | radni prostor štampača za proveru |

Posle izmene pokreni `python strelica.py --check` — ako su `sudari_dron` prazni i svi delovi
`staje: true`, model je i dalje ispravan.
