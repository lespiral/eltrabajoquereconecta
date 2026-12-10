# Pla de treball - Web d'El Trabajo que Reconecta (eltrabajoquereconecta.com)

Última actualització: 10/12/2026 (sessió 1, esquelet a la branca `esquelet`).

## Decisions preses
- 10/12/2026, Aleix: nom del repositori lespiral/eltrabajoquereconecta (públic).
- 10/12/2026, Aleix: món visual = base d'Elara (blau #002445, verd #557e4c, crema, Montserrat i Lato) amb un accent propi. Accent triat: **Agua #1d6f7a** (contrast 5,8 sobre blanc i 5,4 sobre crema; només per a text, enllaços i botons sobre crema o blanc, mai sobre el blau ni el verd). Pendent: apuntar-ho a la Guia de marca (10).

- 10/12/2026, Aleix: correu de contacte de la web = esperanza.activa@elarasocial.com (és el mateix de les webs d'Elara i Camins).

## Estat
- Repositori creat el 10/12/2026 (buit; primer commit a main: README i aquest pla, sense web). GitHub Pages NO activat. DNS: cap servei creat per a aquest domini.
- L'app de Claude de GitHub només té accés a repositoris concrets: s'hi ha afegit aquest el 10/12/2026 (amb l'OK de l'Aleix) perquè hi pugui pujar. A la mateixa pàgina hi ha una sol·licitud de permisos pendent de l'app que NO s'ha tocat.
- Brief i esbós de Gemini: a Drive (GESTIO EMPRESES › El Trabajo que Reconecta › «Claude IA - Web d'El Trabajo que Reconecta»). L'esbós és només referència.

- Branca `esquelet` (NO és a main, no es publica): generador propi (build.py + data/ + src/), castellà a l'arrel i català sota /ca/, hreflang es/ca i x-default a l'es, tipografies pròpies (Montserrat i Lato, OFL), accent Agua. 5 pàgines per llengua (Inicio, La Espiral, El método, Quién soy, Contacto), plantilles d'article, de pràctica guiada (exigeix font, atribució, durada, etapa, advertiment i pas següent) i de biblioteca, sitemap, robots, llms.txt i JSON-LD. Els articles i pràctiques només es generen amb `"approved": true`. Verificat en local amb Chrome (mòbil 390 px i ordinador 1280 px): sense desbordaments ni errors, fonts carregades.
- `docs/` NO es compromet a la branca (és una vista prèvia amb marques [Per confirmar]). Per publicar: treure `docs/` de `.gitignore`, build sense PREVIEW, commit de `docs/`, i només amb el «publica» de l'Aleix.
- Tots els textos de les pàgines són PROPOSTA meva (castellà i català), excepte les dades de «Quién soy», que surten del que l'Aleix ha dit d'ell mateix. Cal que els revisi. «El método»: la marca [Per confirmar] s'ha resolt el 10/12/2026 (opció A de l'Aleix, text proposta meva). Verificat a 2+ fonts: Macy 1929–2025 (va morir el 19/07/2025), Despair and Empowerment Work a finals dels 70, llibres de 1983, 1998 i 2012, Esperanza activa a Ediciones La Llave. Només una font (workthatreconnects.org): Glendinning i Peavey com a co-iniciadors. No inclòs: any de l'edició castellana, Council of All Beings, nom suggerit per Fran Macy.
- Logotip: decidit per l'Aleix el 10/12/2026 (ell confirma que el pot reutilitzar): colors d'Elara (blau #01315b i verd #557e4c) en lloc dels originals (#003d7e i #457c35). Versions noves (PNG, fons transparent) a Drive, a la carpeta «El Treball que Reconnecta» (GESTIO EMPRESES), al costat dels originals, que no s'han tocat: «Logo El Treball que Reconnecta - icona - colors Elara.png» i «... - lletres - colors Elara.png». A la capçalera hi va la icona al costat del nom en castellà o català (el logo amb lletres porta el nom en català). Favicon, apple-touch i imatge Open Graph (es i ca) fets a partir de la icona nova.
- Build sense PREVIEW: 0 marques, OK. build.py admet *cursiva* (a més de **negreta**).
- Falten abans de publicar: dades dels textos legals (NIF, dia, proveïdor del domini) i revisió de l'advocada, GitHub Pages i DNS (cal OK de l'Aleix), pàgina /ecosistema/ (Per confirmar si cal), contingut de la biblioteca.

## Discrepàncies trobades (10/12/2026)
- «01 Mapa digital»: les files d'eltrabajoquereconecta.com i eltreballquereconnecta.cat diuen «En trasllat a SWHosting» (27/11) i autorenovació desmarcada; la fila de SW Hosting (09/12) hi posa el bloqueig activat, i les instruccions del projecte diuen que ja són a SWHosting amb autorenovació activada. Per comprovar a SWPanel.
- La Guia de marca no té el món visual d'El Trabajo que Reconecta.

## Proposta d'estructura (castellà a l'arrel, català sota /ca/; Per confirmar)
- / Inicio · /espiral/ (i una pàgina per etapa) · /biblioteca/ (llista i filtra) · /practicas/<nom>/ · /articulos/<nom>/ · /metodo/ · /ecosistema/ · /quien-soy/ · /contacto/ · textos legals (Protecció de dades).
- Català: /ca/ amb les seves adreces, hreflang es/ca a cada pàgina.
- Escola (fase 2): no es construeix ara i NO es menciona a la web (decidit per l'Aleix el 10/12/2026: ho tenim present però encara no ho diem).

## Tècnic
- Base: no s'ha copiat el build.py d'elarasocial (és molt específic d'Elara: preus, edicions, escenes). S'ha escrit un generador més curt amb el mateix estil (JSON + Jinja + un sol CSS, marques [Per confirmar], un sol H1, títols i descripcions únics) i llengua base configurable. Només s'han copiat les tipografies (OFL).
- Vista prèvia: `PREVIEW=1 python3 build.py` i servir docs/ en local; `SITE_URL=...` per canviar l'adreça.
- Res de Google Fonts ni CDN; YouTube amb youtube-nocookie i clic per carregar.

## Pla de la primera setmana
1. FET: nom del repositori i accés de l'app de Claude. Accent decidit (Agua #1d6f7a).
2. FET (branca `esquelet`, vista prèvia local noindex; falta que l'Aleix la vegi).
3. FET com a proposta: Inicio, Espiral, Método, Quién soy, Contacto (es i ca). Pendent de revisió de l'Aleix.
4. Primer article i, si l'Aleix els té aprovats, una o dues pràctiques.
5. SEO tècnic: FET al generador (sitemap només quan publish.index sigui true). DNS i redirecció del .cat només amb OK explícit.

## Propostes a la portada (decidit per l'Aleix, 10/12/2026)
- Secció «Propostes per viure-ho en persona» amb 3 targetes que enllacen a Elara Social (castellà i català): taller/cicle d'El Treball que Reconnecta, grup regular i acompanyament individual. Els textos són resums meus (proposta) de les pàgines d'Elara; no hi ha preus ni dates, que es consulten a elarasocial.com. Si Elara canvia aquelles pàgines, cal revisar-ho. Camins d'Esperança [Activa] no hi és (només es van triar aquestes tres).

## Articles traslladats d'Elara (decidit per l'Aleix, 10/12/2026)
- Els 2 articles del mètode d'elarasocial.com són ara aquí, en castellà i català, amb `"approved": true` (l'Aleix els va aprovar): «El arte de sostener el mundo…» (2026-03-20; slug ca `lart-de-sostenir-el-mon-…`) i «¿Por qué facilito el Trabajo que Reconecta?» (2026-03-12; slug ca `per-que-facilito-el-treball-que-reconnecta`). Fitxers `data/articles/` i `data/ca/articles/` (stems `el-arte-de-sostener-el-mundo` i `por-que-facilito`). El cos és el text de l'Aleix, sense canvis; només s'hi han afegit `description` (PROPOSTA meva, 1 frase) i els subtítols h3 (la plantilla ara admet `{"h3": …}`).
- No s'ha traslladat la foto (aquesta web encara no té canal d'imatges d'article; Per confirmar si es vol, i amb quina font/llicència).
- La biblioteca (/biblioteca/ i /ca/biblioteca/) ja existeix amb aquests 2 articles.
- NO s'ha tocat el repositori d'Elara: els articles hi continuen publicats. Cal un prompt per al projecte web d'Elara (redirecció o retirada, i enllaç cap aquí; Per confirmar què prefereix l'Aleix). Fins que no es faci, hi ha contingut duplicat entre les dues webs (el canonical de cada web apunta a ella mateixa).

## Textos legals (10/12/2026)
- El projecte «Protecció de dades» va crear el document de Drive «Per al projecte Web d'El Trabajo que Reconecta: què cal canviar – 2026-12-10» (carpeta «Claude IA - Protecció de dades»): 3 textos (avís legal, privacitat, galetes «cap galeta», sense bàner), peu de pàgina i frase a Contacto. Esborrany, no és consell legal: ho ha de revisar l'advocada (Begonya Porcel Monfort).
- Titular: Aleix Boronat Monfort a títol personal (opció A triada per l'Aleix el 10/12/2026, com Elara i Camins). Contacte visible esperanza.activa@elarasocial.com; drets: lespiral@lespiral.cat (Per confirmar que val per a aquesta web).
- Aplicat a la branca `esquelet`: pàgines /aviso-legal/, /politica-de-privacidad/, /politica-de-cookies/ i /ca/avis-legal/, /ca/politica-de-privacitat/, /ca/politica-de-galetes/; enllaços al peu (`footer.legal` a site.json, `legal_title` a cada pàgina) i bloc «Tus datos / Les teves dades» a Contacto (camp `more` de les seccions de text per enllaçar una pàgina).
- NIF: l'Aleix el va donar al xat el 10/12/2026 i coincideix amb l'avís legal publicat d'elarasocial.com; ja és a l'avís legal (es i ca; és públic per llei, no es repeteix en aquest pla). Proveïdor del domini: SWHosting (SW Hosting & Communications Technologies SL), resolt el 10/12/2026 amb la lectura del panell que ha fet el projecte «Assistent de gestió i continuïtat»: trasllat acabat (.cat 02/12, .com 03/12), bloqueig de transferència activat el 09/12, caducitat 14/02/2028, autorenovació activada, cap servei DNS/redirecció associat. Titular registral: .com Aleix Boronat Monfort; .cat «Aleix Boronat - El Treball que Reconnecta» (Per confirmar si és el nom que vol). Els servidors de noms són encara els antics d'Arsys i els dos dominis no resolen (SERVFAIL, deducció de l'Assistent). Pendent segons l'Assistent: tiquet a Arsys per anul·lar la baixa programada del .cat per al 14/02/2027. Les 6 marques [Per confirmar] que queden són només el dia d'actualització dels textos legals (es posa el dia de publicar).
- Notes del document que NO són al text publicat i que cal portar a l'advocada: si l'avís legal és obligatori; frase «no substitueixen un professional de la salut»; termini d'un any per als correus (proposta, com elarasocial.com); transferències fora de la UE; permís per citar material de Macy i Johnstone; si no hi ha jurisdicció.
- Si s'afegeix YouTube, Thinkific, formulari, analítica, mapes o botó de WhatsApp: avisar abans el projecte «Protecció de dades» (taula del punt 4 del document).
- Comprovat: el repositori (públic) només conté els correus esperanza.activa@elarasocial.com i lespiral@lespiral.cat; cap altra dada de persones.
- Cal que el projecte «Protecció de dades» comprovi els textos a la web publicada (castellà i català) un cop publicada.

## Elara i els articles (decisió de l'Aleix, 10/12/2026, 17:53)
- elarasocial.com conserva les dues targetes d'article (foto, data, títol, intro) i l'enllaç apunta a aquesta web. Per cada article nou d'aquí, Elara afegirà una targeta nova. Les fotos queden a Elara (aquí no n'hi ha; si es volen, decidir font i permís).
- Elara NOMÉS ha de canviar els enllaços quan aquesta web estigui publicada (ara el domini no resol: servidors de noms d'Arsys, falta GitHub Pages i DNS). Les pàgines pròpies dels articles a Elara: redirecció (meta refresh + canonical, GitHub Pages no fa 301) o retirar; ho decideix el projecte web d'Elara.
- Per cada article nou publicat aquí: passar a l'Aleix una fitxa per al projecte d'Elara (títol, data, intro d'1-2 frases, URL es i ca).
- Prompt per a Elara donat a l'Aleix el 10/12/2026 (a aplicar només després de publicar aquesta web).

## Imatges dels articles (10/12/2026)
- Origen: carpeta de Drive «Elara Social › Claude IA - Web en castellà de Camins d'Esperança [Activa] (esperanzaactiva.org) › Imatges per a la web»: `elara-articles-sostenir-el-mon.jpg` (article «El arte de sostener el mundo») i `elara-articles-facilito-tqr.jpg` (article «Por qué facilito…»). Són imatges generades amb IA, segons l'Aleix; no cal dir-ho a la web (decisió seva).
- A la web (branca esquelet): `src/img/articles/<stem>.jpg` (1200 px) i `<stem>-card.jpg` (640 px); camp `image: {file, alt}` als JSON dels articles (es i ca); es mostren a la capçalera de l'article, a la targeta de la biblioteca, a og:image i a JSON-LD. Alt neutre i descriptiu, sense text que les presenti com a fotos d'un esdeveniment real.
- Per confirmar amb l'advocada (Begonya Porcel Monfort): si hi ha obligació d'indicar que una imatge realista és generada amb IA (normativa europea de transparència) i les condicions d'ús comercial de l'eina que les ha generat. No és consell legal. Mentrestant, no hi ha cap peu de foto que les presenti com a reals.
- Si es volen més imatges d'altres articles, mateix procediment (la carpeta té més imatges; escollir-les amb l'Aleix).

## Preguntes per a l'advocada: respostes de l'Aleix (10/12/2026, una per una)
1. Imatges generades amb IA: es publiquen sense indicació; ho preguntarà a l'advocada (si diu que cal avisar-ho, es canvia).
2. Avís de salut: més explícit. Text nou a l'avís legal (es i ca) = PROPOSTA meva, a revisar per l'advocada: no és un tractament mèdic ni psicològic, no substitueix un professional ni una psicoteràpia, si cal ajuda consultar un professional, en urgència 112.
3. Pràctiques: adaptades amb paraules pròpies i amb atribució (norma del projecte). L'advocada ha de dir com citar-les.
4. Conservació dels correus: 2 anys (canviat a la privacitat, es i ca). Elara diu 1 any: caldria alinear-ho (Per confirmar amb l'advocada i amb «Protecció de dades»).
5. Cursos de pagament a Thinkific amb enllaç des d'aquesta web: advocada = condicions de contractació, desistiment i política de privacitat de Thinkific; gestoria = alta d'activitat i factura. Quan hi hagi el primer enllaç: afegir a la privacitat la frase sobre Thinkific («Enllaços a altres webs») i avisar «Protecció de dades» (no s'ha afegit encara perquè no hi ha cap enllaç a Thinkific).
6. Titular: només l'Aleix, a títol personal (sense canvis).
- Preguntes que van directament a l'advocada (sense decisió prèvia de l'Aleix): si l'avís legal és obligatori (art. 10 LSSI); si la pàgina de galetes «cap galeta» és prescindible; transferències fora de la UE (GitHub, Google); jurisdicció; YouTube amb «clic per carregar» quan hi sigui.

## Publicació (10/12/2026)
- FET: dates legals posades (10/12/2026), indexació activada, build final (0 marques, CNAME, sitemap, robots, llms), verificat en mòbil i ordinador, `main` actualitzat (commit e9b748d) i pujat a GitHub. Branca `esquelet` conservada.
- FET (10/12/2026 18:2x): GitHub Pages activat (main › /docs, 4t intent; els 3 primers van donar error 500 de GitHub). Domini personalitzat eltrabajoquereconecta.com agafat del fitxer CNAME; «DNS check in progress»; Enforce HTTPS no disponible fins que el DNS apunti a GitHub.
- PENDENT després: DNS a SWPanel (A de @ a les 4 IP de GitHub Pages; CNAME www → lespiral.github.io; el .cat ja no es redirigeix, vegeu decisió del 18:42) NOMÉS amb OK de l'Aleix; anul·lar baixa programada del .cat a Arsys (projecte Assistent de gestió); «Enforce HTTPS» a Pages; còpia de seguretat + Protocol d'emergència; Search Console/Bing; prompt per a Elara.

## Decisions legals preses per Claude (10/12/2026, a petició de l'Aleix; NO és consell legal, sense revisió de l'advocada)
Fonts consultades: Comissió Europea (pàgina de directrius sobre l'art. 50 de la Llei d'IA, aplicable des del 2/8/2026), resums d'Orrick, ecovis.lt, article50.io; INCIBE i Legiscope (LSSI art. 10); Guia de cookies de l'AEPD (jul. 2023); docs de GitHub (Pages registra la IP per seguretat).
- Imatges IA: art. 50(4) exigeix etiqueta visible si són «deepfake» (semblen reals i podrien passar per autèntiques; el context decideix). Vaig afegir un peu «Imatge creada amb IA», però l'Aleix el va treure (10/12/2026): les imatges es publiquen SENSE indicació, decisió seva. El suport tècnic queda (camp opcional `image.caption` a l'article). Pendent: que l'advocada ho confirmi; si diu que cal, tornar-hi.
- Avís legal: es manté (LSSI art. 10; la web promociona tallers i cursos = activitat econòmica).
- Galetes: es manté la pàgina «cap galeta» sense bàner (AEPD: sense galetes no tècniques no cal consentiment; la pàgina no és obligatòria però no fa mal).
- Transferències: es manté la frase genèrica (GitHub i Google poden tractar dades fora de la UE amb les garanties del RGPD). No s'ha pogut confirmar l'adhesió de GitHub al Data Privacy Framework (només clàusules contractuals tipus, segons fonts secundàries); per això no s'afegeix cap afirmació més concreta.
- Pendent a confirmar amb l'advocada (ja no com a document apart): imatge IA, retenció 2 anys vs 1 any d'Elara, Thinkific.

## DNS de eltrabajoquereconecta.com a SWPanel (10/12/2026, vespre)
- Servei «Hosting DNS Free» (EM500, 0 €) creat per l'Aleix (ell va acceptar el contracte i va introduir les seves dades).
- Zona DNS feta per Claude amb l'OK explícit de l'Aleix: 4 registres A a l'arrel (185.199.108.153, .109.153, .110.153, .111.153), CNAME `www` → `lespiral.github.io`, i els NS que assigna SWPanel (dns2.swpanel.com, dns3.swpanel.com). L'A per defecte (81.25.112.96) esborrat.
- Servidors de noms del domini canviats d'Arsys (dns43/dns44.servidoresdns.net) a `dns2.swpanel.com` i `dns3.swpanel.com` (l'Aleix va dir «Ho fas tu» per a la casella de responsabilitat). Només el .com; el .cat NO s'ha tocat.
- DECISIÓ de l'Aleix (10/12/2026, 18:42): eltreballquereconnecta.cat NO es renova ni es paga; es deixa caducar (baixa programada d'Arsys per al 14/02/2027). Per tant NO hi haurà redirecció del .cat ni cal anul·lar la baixa. La versió en català viu a eltrabajoquereconecta.com/ca/. Cal avisar el projecte «Assistent de gestió i continuïtat» (el seu pendent d'anul·lar la baixa queda sense efecte) i no promocionar mai aquesta adreça .cat.
- Pendent: esperar propagació (minuts a hores); mirar que GitHub Pages passi el «DNS check» i activar «Enforce HTTPS»; comprovar https://eltrabajoquereconecta.com i /ca/.
- Trucs SWPanel: el «Guardar canvis» de «Modificar» no s'activa → crear nou registre i esborrar l'antic; el camp Host de l'arrel ha d'anar BUIT (no «@»); als formularis, després d'escriure, `End BackSpace <última lletra>` activa la validació; als hostnames del domini cal prémer el botó «Canviar DNS» de cada fila i escriure tot seguit.

## Millores de l'auditoria, fase 1 (10/12/2026, branca `millores-fase1`, NO publicada)
- Font: Drive › «Claude IA - Gestor De Disseny de Producte Digital» › «86 Auditoria i millores d'eltrabajoquereconecta.com (10/12/2026)». Ordre del projecte «Gestor de disseny»: aplicar a la branca i no publicar fins que l'Aleix digui «publica».
- Fet (commit 15da745): H1 «Atravesar en compañía lo que nos duele del mundo» / «Travessar en companyia allò que ens fa mal del món» (decisió de l'Aleix); botons «Recorre la Espiral» + «Leer los artículos» i final «Escríbeme» (ES/CA); targeta «Prácticas guiadas» marcada «En preparación»; «Artículos» enllaça a la Biblioteca; bloc «Para leer» amb els 2 articles; propostes d'Elara amb títol «Taller o ciclo en grupo» i tres enllaços diferents amb «se abre otra web»; títol de pestanya de la portada «… el método de Joanna Macy en español» / «… en català»; bloc «Cómo lo citamos» tret d'«El método» (i la frase «no es la web oficial…» treta del tot, decisió de l'Aleix); subtítol i kicker d'«El método» ajustats.
- També canviat per coherència (a revisar per l'Aleix): metadescripció de portada, descripció del lloc, text del peu i subtítol de la Biblioteca ja no diuen «prácticas guiadas» com a disponibles (la Biblioteca diu que estan en preparació). Els textos nous (lead de portada, intro de «Para leer», kickers) són PROPOSTA.
- Nou al generador: tipus de secció `articles`, camp de pàgina `tab_title`, `cta2`, `path` i `note` a les targetes.
- Resultat de la cerca de frases semblants: cap altra frase tipus «web oficial» ni «Cómo lo citamos» a portada, «La Espiral» o Biblioteca; l'única menció a «fuente y atribución» que quedava era el subtítol de la Biblioteca (canviat) i la plantilla de les futures pràctiques (correcta).
- Verificat amb build de vista prèvia (0 errors) i captures a 390 i 1440 px, sense desbordament ni errors de JS. Falta passar a main amb un build final (no preview) quan l'Aleix digui «publica».
- Fase 2 (graella 1/2/3 columnes, àrees tàctils 44 px, 14 px mínim, «Cuidar el ritmo» a una línia fora d'«La Espiral», final d'article, «Quién soy»/«El método» ampliats, infografies): pendent d'aprovació de l'Aleix.
- HTTPS: el DNS (A i www) ja resol bé, però GitHub segueix amb «DNS check in progress» (19:20); tornar a mirar i activar «Enforce HTTPS».
- Còpia de seguretat: pendent; un zip de main (1,6 MB) no es pot pujar a Drive des d'aquest entorn (el repositori públic a GitHub és la còpia). El «Protocol d'emergència» es pot escriure com a document de Drive.

## Decisions pendents de l'Aleix
- Fonts, llicències i atribució de les pràctiques; circuit Creació de cursos → Revisor → aquí.
- Veu dels àudios.

## Trucs que funcionen
- Captures de verificació: servidor `python3 -m http.server` a docs/ i Chrome del servidor (/usr/bin/google-chrome) amb Playwright (`executable_path`, `--no-sandbox`).
- Si git no pot pujar a un repositori nou: afegir-lo a l'app de Claude a github.com/settings/installations (Repository access) i acabar la sincronització a claude.ai.

## Xat «Disseny i contingut» (10/12/2026, vespre) — branca `quien-soc-foto`, PUBLICADA a main el 10/12/2026 (a petició de l'Aleix: «publica»)
- Divisió de feina decidida pel projecte «Gestor de disseny»: aquest xat fa canvis de DISSENY i CONTINGUT; l'altre xat («Web El Trabajo que Reconecta») fa els tècnics (HTTPS, DNS, còpia de seguretat).
- Estat trobat en començar: `main` = a115aa9 (19:06, «Publicacio: fase 1 de l'auditoria»), que ja inclou la fase 1; la branca `millores-fase1` (a7cfbc4) és un avantpassat de `main`. La secció anterior d'aquest pla encara diu «NO publicada»: a revisar pel xat tècnic.
- A) «Quién soy» / «Qui sóc»: text nou de l'Aleix (PROPOSTA pendent de revisió: «cofundé L'Espiral» vs «fundador d'Elara Social»; «Desarrollo Humano / Desenvolupament Humà» és traducció nostra del subtítol). Enllaç a l'article «¿Por qué facilito…?». Sense fitxes de l'equip d'Elara. Sense enllaç a «Sobre nosotros» d'Elara (no consta l'URL; decidir si es vol).
- B) Foto: l'Aleix va corregir la foto (10/12/2026, 19:15): la d'«03 Fotos» (fons verd desenfocat) NO és la seva i s'ha retirat de tot. La bona és «aleix boronat Elara Social.png» (643×783, 705.319 bytes; Drive › Claude IA - Web Espiral Osona › «Fotos Col·laboradors»; és la que fa servir elarasocial.com a «Sobre nosotros»). Retall vertical 4:5 (626×783) centrat a la cara; `src/img/quien-soy/aleix-boronat-400.webp` (27 KB) i `-600.webp` (52 KB), amb srcset, width/height i alt «Retrato de Aleix Boronat» / «Retrat de l'Aleix Boronat». Sense caption. Fotos de Joanna Macy i Chris Johnstone a la mateixa carpeta: NO s'usen a «El método» sense consultar-ho (font i permís); proposar primer alternatives sense foto (nom, anys i frase curta).
- Nou al generador: tipus de secció `profile` (foto + text, camp `image {file, alt}` i `more {path|page, label}`); el camp `more.path` també val per a les seccions `text`. CSS `.profile`.
- Verificat: build normal i amb PREVIEW sense errors (0 marques), un sol H1, sense desbordament horitzontal i sense errors de consola a 390 i 1440 px (es i ca). No s'ha tocat `docs/`: cal un build final quan l'Aleix digui «publica».
- No tocat per ordre del projecte «Gestor de disseny»: portada i «El método» fins que l'Aleix ho confirmi. Fase 2 (graella 1/2/3 columnes, àrees tàctils 44 px, 14 px mínim, «Cuidar el ritmo» a una línia, final d'article, «El método» ampliat, infografies): pendent que l'Aleix l'aprovi.
- Observació: el lead de «Quién soy» diu «Quien acompaña estas prácticas…» i encara no hi ha pràctiques publicades; no s'ha canviat (no era a l'encàrrec).

## Portada: dues infografies (10/12/2026, 19:3x) — branca `portada-infografies`, PUBLICADA a main el 10/12/2026 (a petició de l'Aleix: «publica»)
- Font: Drive › Claude IA - Gestor De Disseny de Producte Digital › «87 Pla: dues infografies per a la portada…». L'Aleix va donar el vistiplau per començar (xat) i va triar el titular i els botons del doc 87 (substitueixen els de la fase 1, que eren «Atravesar en compañía…», «Recorre la Espiral» i «Leer los artículos»).
- Heroi: H1 «Del dolor por el mundo a la acción con esperanza» / «Del dolor pel món a l'acció amb esperança», subtítol de 4 passos, botons «Recorrer La Espiral» (espiral/) i «Cómo funciona el método» (metodo/). Infografia SVG pròpia (`tools/genera-infografia.py` → `src/templates/_infografia.html`; no editar a mà): fil enredat (sol) que es desenreda i entra en una espiral de 4 nodes, punt sol al centre i fletxa discontínua «volver a la acción» (adaptació, no còpia, del nus d'elarasocial.com). role=img + aria-label (`infographic.alt` a inicio.json), llegenda en HTML amb els noms de les 4 etapes agafats de la secció «steps» de la mateixa pàgina (no els del doc 87: «Partir de la gratitud», «Honrar nuestro dolor por el mundo», «Ver con ojos nuevos», «Seguir adelante»). Animació CSS d'un sol cop (≈5 s) només amb prefers-reduced-motion: no-preference; per defecte, versió estàtica. Número dels nodes ≥14,6 px a 358 px d'amplada.
- Banda `route` just darrere de «La Espiral, en cuatro pasos» (el doc 87 la deia «El camino La Espiral»): «Pronto podrás recorrer la Espiral en siete pasos, gratis», 3 targetes (Lee la Espiral → espiral/; Practica caminando · «Próximamente» ressaltada; Vívelo con otras personas → àncora a «Propuestas…» d'aquesta mateixa pàgina, sense URL nova d'Elara), botó «Avísame cuando se abra» → https://esperanzaactiva.org (ca: https://xn--esperanaactiva-mjb.cat = esperançaactiva.cat) a la mateixa pestanya, nota «Aquí no pedimos tu correo». Cap formulari ni dada.
- Verificat a Caminos (10/12/2026, WebFetch): esperanzaactiva.org diu «gratuïts, 7 passos», «5 cursos en preparación», «Avísame cuando se abra» i «escucha una práctica guiada, camina una ruta cerca de casa y da un primer paso posible». NO parla d'un «momento para integrarlo» (el doc 87 sí): a la targeta 2 he posat el que diu Caminos (pràctica guiada, ruta per caminar a prop de casa i primer pas possible). esperanzaactiva.org NO té versió catalana visible; esperançaactiva.cat existeix, carrega i és en català amb «Avisa'm quan s'obri».
- Textos catalans = PROPOSTA meva (el doc 87 deixava la traducció pendent). Quan s'obri el primer curs: titular «Empieza tu primera práctica», treure «Próximamente» i botó «Empezar el primer paso» (avís de l'Aleix).
- Canvis menors: `.kicker--light` (només l'heroi) a 14 px. Nou tipus de secció `route` al generador, CSS `.hero__fig`, `.ig-*`, `.route__*`.
- Verificat: build normal i PREVIEW sense errors ni [Per confirmar]; 390 i 1440 px, es i ca: un sol H1, sense desbordament, cap text <14 px, botons 44–45 px, sense errors de consola; animació acaba igual que la versió estàtica (només 264 píxels d'antialiàsing de 227.000).
- No tocat: «El método», textos legals. Publicat amb build final (0 marques) i commit de docs/; a les pàgines legals només canvia el token ?v= dels estils. Pendent després de publicar: mirar la web en viu (el DNS check/HTTPS de GitHub Pages és del xat tècnic), revisió dels textos catalans per l'Aleix, decidir si es manté la targeta «Prácticas guiadas · En preparación», avisar «Protecció de dades» dels enllaços nous a Caminos.
- Per decidir: la banda repeteix en part la targeta «Prácticas guiadas · En preparación» de «Qué vas a encontrar aquí»; mantenir-les totes dues o treure-la.

## Doc 88: menú, La Espiral, Esperanza Activa i banda (10/12/2026, 21:xx) — branca `esperanza-activa`, PUBLICADA a main (a petició de l'Aleix: «publica»)
- Font: Drive › Claude IA - Gestor De Disseny de Producte Digital › «88 Pla: canvis de menú, La Espiral, Esperanza Activa i banda». Substitueix el punt «banda» del doc 87.
- «El método» ja no existeix: la pàgina és **«Esperanza Activa»** (/esperanza-activa/, ca: /ca/esperanca-activa/). Menú: Inicio · La Espiral · Esperanza Activa · Biblioteca · Quién soy · Contacto. Redirecció de /metodo/ i /ca/metode/ (meta refresh + canonical + noindex; GitHub Pages no fa 301) amb el camp de pàgina `redirect_from` (build.py). Les adreces velles no són al sitemap; sí les noves, amb hreflang.
- Botó secundari de l'heroi: «Qué es la Esperanza Activa» / «Què és l'Esperança Activa».
- La Espiral: capçalera blava (`"head": "blue"` a la pàgina), 4 targetes d'etapa (tipus `stages`: número gran, icona SVG pròpia aria-hidden, 2 frases, frase destacada), nota de bucle (`loop`), «Cuidar el ritmo» i bloc ORIGEN (`origin`): foto de Joanna Macy (Drive › Fotos Col·laboradors › «Joanna Macy.png», 447×399, NO ampliada; `src/img/espiral/joanna-macy-340/-447.webp`) i el text «Origen» del vell /metodo/ en dos paràgrafs. Peu de la foto: NOMÉS «Joanna Macy (1929–2025)» (ordre de l'Aleix: no publicar «[Crédito de la foto: por confirmar]»). Substitueix el bloc «Cómo usarla» (la nota de bucle diu el mateix; «cada práctica indica la etapa» no s'hi diu perquè encara no hi ha pràctiques).
- NO afegida la frase «Esta web es un proyecto propio y no es la web oficial del método»: el doc 88 la recomana, però el 10/12 l'Aleix va decidir treure-la del tot. Si la vol, tornar-hi.
- Esperanza Activa: capçalera blava; «Qué es» + comparació en dues columnes (`compare`; la segona ressaltada en aigua clar); «Tres movimientos, un camino» (`moves`; els noms són una síntesi meva, **per confirmar amb l'Aleix**); «Tres niveles: persona, grupo y comunidad» (`levels`, una sola enllaç a Elara: /es/que-hacemos/ i /que-fem/); banda de Caminos; «Cuidar el ritmo». Frases de les targetes dels nivells: adaptació meva de la pàgina d'Elara (Elara no defineix els tres nivells apart; Persona/Comunitat són paràfrasi de les seves descripcions, Grupo és meva). Textos catalans = PROPOSTA meva.
- Banda «Siete pasos para caminar la Espiral, gratis» (tipus `caminos`; contingut a `bands.caminos` de data/site.json i data/ca/site.json, usada a la portada i a Esperanza Activa): espiral de 7 nodes (`tools/genera-espiral7.py` → `src/templates/_espiral7.html`; no editar a mà), llegenda Practica/Camina/Integra, botó «Conocer Caminos de Esperanza» → esperanzaactiva.org (ca: esperançaactiva.cat), nota «Es gratuito…». Sense «Próximamente» ni «Empieza ya». El tipus `route` del doc 87 s'ha eliminat. Quan Caminos obri el primer curs: botó «Empezar el primer paso» (avís de l'Aleix).
- Pendent: crèdit i permís d'ús de la foto de Joanna Macy (l'Aleix el confirmarà; quan arribi, afegir-lo a `image.caption` a data/pages/espiral.json i data/ca/pages/espiral.json); confirmar noms dels 3 moviments; l'Aleix revisa els textos catalans; avisar «Protecció de dades» dels enllaços nous (esperanzaactiva.org/.cat i elarasocial.com, només enllaços); els números grans de les etapes (#b9d4ad) són decoratius (contrast baix, com demana el doc).
- Truc: el tipus de secció es defineix a `SECTION_TYPES` de build.py i a src/templates/parts.html; les icones són a la macro `icon()` de parts.html.
