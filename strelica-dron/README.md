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
| Dužina (sa stabilizatorima) | 374 mm |
| Dijagonala motora | 230 mm |
| Raspon stabilizatora na repu | 140 mm |
| Prečnik trupa | 72 mm |
| Raspon preko elisa | 357 mm |
| Elise | 5″ (127 mm), potisne, trokrake |
| Masa štampanih delova | 373 g (siva ASA) |
| Poletna masa (6S 1300) | ~872 g |
| Težište | 164 mm od dna repa |
| Ekvivalentna ravna ploča (otpor) | 25,2 cm² pri 162 km/h |
| Potisak / masa | ~6 (2207 1950KV, 6S) |
| Realna brzina u horizontali | 140–165 km/h |
| Rampa | 2020 profil 800 mm ili DIN šina TS35, uglovi 0/45/60/75/90° |
| Materijal za štampu | siva ASA (Nature3D) — svi delovi |

Provere su programske (`python cad/strelica.py --check`): sudari delova, zazori elisa prema svim
delovima i prema rampi, visina elisa iznad tla po uglu rampe, staje li svaki deo na ploču
štampača, masa i težište. Rezultati su u [`izvestaj.json`](izvestaj.json).

---

## Fajlovi

```
strelica-dron/
├── cad/strelica.py      parametarski model (sve mere na jednom mestu)
├── stl/                 19 delova, već okrenutih za štampu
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
| `glavcina` | 1 | ASA | 35 % | donji čep na ploči, brim | 64 g |
| `trup_gornji` | 1 | ASA | 22 % | uspravno | 25 g |
| `trup_donji` | 1 | ASA | 22 % | uspravno | 38 g |
| `nos_kamera25` ili `nos_kamera40` | 1 | ASA | 20 % | osnovom na ploči | 44 g |
| `rep` (sa 4 stabilizatora) | 1 | ASA | 20 % | suknjom na ploči, **brim 5 mm** | 69 g |
| `krak` | 4 | ASA | 30 % | motorskom ravni na ploči | 4× 31 g |
| `ploca_konektora` | 1 | ASA | 60 % | ravno, čep nagore | 3 g |
| `kapica_porta` | 1 | TPU 95A ili ASA | 40 % | ravno | 2 g |
| `klizac_A`, `klizac_B` | 1+1 | ASA | 100 % | glavom na ploči | 3 g |
| `klizac_din_A`, `klizac_din_B` | 1+1 | ASA | 100 % | na boku | 8 g |
| `sablon_busenje` | 1 | ASA | 15 % | ravno, brim | — |
| `rampa_zglob` | 1 | ASA | 40 % | ravno | — |
| `rampa_stopa` | 1 | ASA | 40 % | bokom na ploči | — |
| `rampa_granicnik` | 1 | ASA | 40 % | sedlom uspravno | — |
| `rampa_granicnik_din` | 1 | ASA | 40 % | kandžama na ploči, **sa brim-om** | — |
| `rampa_kapa_profila` | 3 | ASA | 25 % | ravno | — |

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
  `glavcina`, `sablon_busenje` (203 mm);
* ploču obrisati izopropanolom; po potrebi tanak sloj lepka u stiku;
* štampač dalje od vrata, prozora i promaje — jedan nalet hladnog vazduha odlepi ugao.

ASA je UV-postojana i ne omekšava u vrelom autu (Tg ~105 °C), pa je za letelicu koja stoji na suncu
bolja od PETG-a. **PLA ne koristiti.** Ventilacija: ASA ispušta stiren — štampati u prozračenoj
prostoriji ili sa filterom.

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
| **ASA siva 1 kg** | Nature3D — ceo dron i rampa | — | domaći proizvođač filamenta |
| TPU 95A 0,75 kg (opciono) | PolyFlex TPU95, filamenti.rs | 3.800 RSD | [filamenti.rs](https://filamenti.rs/product/polyflex-tpu95-black-075kg/) |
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

### Budžet otpora na 162 km/h (45 m/s)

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
koja bi nosila deo težine pa bi dron leteo položenije, sa manjim napadnim uglom. To je druga
letelica — opisana u odeljku o stabilizatorima.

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
8. **Antena.** Rupa za SMA je nagnuta 55° unazad, pa antena leži niz trup umesto poprečno na
   struju. Jedna izmena, −0,37 N.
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

1. **Umetci.** Lemilicom na 230 °C utisni M3 mesingane umetke u rupe ⌀4,0 mm: 4 u glavčinu (stek),
   6 u spojeve trupa, 1 za klizač A, 1 za klizač B, 2 u rep (ploča konektora). ASA prima umetak
   lakše od PETG-a — grej lemilicu na 220 °C i ne guraj preduboko.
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
8. **Klizači.** M3×12 u trup — `klizac_A/B` za 2020 ili `klizac_din_A/B` za DIN šinu.
   Nogu nema: stabilizatori na repu su štampani u komadu sa repom i oni nose dron pri sletanju.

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
3. Rampa 60°, lebdenje 2 m / 10 s, sletanje na stabilizatore, proveri temperaturu motora.
4. Rampa 75–90°, prolaz pravo gore 50 m, pa horizontalni let i krug.
5. Tek onda brzinski prolazi — u pravcu bez ljudi, sa posmatračem.

---

## Pravila u Srbiji

* **Do 28. 2. 2027.** važi Pravilnik o bespilotnim vazduhoplovima (Sl. glasnik RS 1/2020). Dron od
  ~872 g je klasa 2 (500 g – 5 kg): upis u evidenciju Direktorata civilnog vazduhoplovstva,
  osiguranje i odobrenje leta za većinu scenarija.
* **Od 1. 3. 2027.** primenjuju se pravila usklađena sa EU 2019/947: registracija operatora,
  online obuka i ispit A1/A3, oznaka operatora na dronu. Ovaj dron bez prepravki spada u **A3** —
  minimum 150 m od stambenih, poslovnih i industrijskih zona.
* **Visina** do 120 m, u vidnom polju, dalje od aerodroma, nikad nad skupom ljudi.
* **RATEL:** 5,8 GHz video do **25 mW EIRP**; 2,4 GHz do 10 mW (do 100 mW uz prijavu). Predajnici
  od 600 mW–1,6 W koji se prodaju za FPV **nisu** dozvoljeni — drži izlaz na 25 mW u OSD-u.
* Poletna masa od ~872 g je **ispod 900 g**, pa dron po EU pravilima spada u klasu C1. Rezerva je
  mala: svaka dodata kamera ili veći paket je vraća preko granice. Karbonske cevi 10×10 umesto
  aluminijumskih skidaju još 19 g, ispuna krakova 18 % još 16 g.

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
| `FAIR_C`, `FAIR_T`, `FAIR_TE_T` | tetiva, debljina i izlazna ivica preseka kraka |
| `ROOT_C_K` | korensko zaobljenje kraka (tetiva uz trup / nominalna) |
| `TC_END_Z`, `TC_END_R` | dužina i baza repnog konusa (ugao sužavanja) |
| `SMA_SWEEP` | nagib rupe za antenu unazad |
| `V_REF`, `ALFA_KRST` | uslov za koji se računa budžet otpora |
| `FIN_R_TIP`, `FIN_T` | raspon i debljina stabilizatora na repu |
| `FIN_Z0`, `FIN_Z1` | gde peraje počinje i gde se oslanja pri sletanju |
| `RAIL_LEN`, `LOCK_ANGLES` | dužina šine i uglovi rampe |
| `DIN_W`, `DIN_DEPTH` | geometrija DIN šine (35×7,5 ili 35×15) |
| `PRINTER` | radni prostor štampača za proveru |

Posle izmene pokreni `python strelica.py --check` — ako su `sudari_dron` prazni i svi delovi
`staje: true`, model je i dalje ispravan. Izveštaj sadrži i `stabilnost`: centar pritiska i rezervu
sa perajima i bez njih, pa se efekat svake promene `FIN_*` odmah vidi u brojkama.
