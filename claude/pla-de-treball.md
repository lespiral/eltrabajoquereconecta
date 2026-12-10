# Pla de treball - Web d'El Trabajo que Reconecta (eltrabajoquereconecta.com)

Última actualització: 10/12/2026 (sessió 1).

## Decisions preses
- 10/12/2026, Aleix: nom del repositori lespiral/eltrabajoquereconecta (públic).
- 10/12/2026, Aleix: món visual = base d'Elara (blau #002445, verd #557e4c, crema, Montserrat i Lato) amb un accent propi. Accent triat: **Agua #1d6f7a** (contrast 5,8 sobre blanc i 5,4 sobre crema; només per a text, enllaços i botons sobre crema o blanc, mai sobre el blau ni el verd). Pendent: apuntar-ho a la Guia de marca (10).

- 10/12/2026, Aleix: correu de contacte de la web = esperanza.activa@elarasocial.com (és el mateix de les webs d'Elara i Camins).

## Estat
- Repositori creat el 10/12/2026 (buit; primer commit a main: README i aquest pla, sense web). GitHub Pages NO activat. DNS: cap servei creat per a aquest domini.
- L'app de Claude de GitHub només té accés a repositoris concrets: s'hi ha afegit aquest el 10/12/2026 (amb l'OK de l'Aleix) perquè hi pugui pujar. A la mateixa pàgina hi ha una sol·licitud de permisos pendent de l'app que NO s'ha tocat.
- Brief i esbós de Gemini: a Drive (GESTIO EMPRESES › El Trabajo que Reconecta › «Claude IA - Web d'El Trabajo que Reconecta»). L'esbós és només referència.

## Discrepàncies trobades (10/12/2026)
- «01 Mapa digital»: les files d'eltrabajoquereconecta.com i eltreballquereconnecta.cat diuen «En trasllat a SWHosting» (27/11) i autorenovació desmarcada; la fila de SW Hosting (09/12) hi posa el bloqueig activat, i les instruccions del projecte diuen que ja són a SWHosting amb autorenovació activada. Per comprovar a SWPanel.
- La Guia de marca no té el món visual d'El Trabajo que Reconecta.

## Proposta d'estructura (castellà a l'arrel, català sota /ca/; Per confirmar)
- / Inicio · /espiral/ (i una pàgina per etapa) · /biblioteca/ (llista i filtra) · /practicas/<nom>/ · /articulos/<nom>/ · /metodo/ · /ecosistema/ · /quien-soy/ · /contacto/ · textos legals (Protecció de dades).
- Català: /ca/ amb les seves adreces, hreflang es/ca a cada pàgina.
- Escola (fase 2): no es construeix ara.

## Tècnic
- Base: sistema de lespiral/elarasocial (build.py, data/, plantilles, Montserrat i Lato allotjades). Allà el català és la llengua base (unes 27 referències a «ca» a build.py, més x-default i la 404): cal fer la llengua base configurable.
- Res de Google Fonts ni CDN; YouTube amb youtube-nocookie i clic per carregar.

## Pla de la primera setmana
1. FET: nom del repositori i accés de l'app de Claude. Accent decidit (Agua #1d6f7a).
2. Esquelet en una branca, amb vista prèvia noindex.
3. Pàgines base amb textos de l'Aleix (els nous, com a proposta): Inicio, Espiral, Método, Quién soy, Contacto.
4. Primer article i, si l'Aleix els té aprovats, una o dues pràctiques.
5. SEO tècnic: sitemap, robots, llms.txt, JSON-LD. DNS i redirecció del .cat només amb OK explícit.

## Decisions pendents de l'Aleix
- Si els 2 articles del mètode d'elarasocial.com es traslladen aquí.
- Fonts, llicències i atribució de les pràctiques; circuit Creació de cursos → Revisor → aquí.
- Veu dels àudios.

## Trucs que funcionen
- Si git no pot pujar a un repositori nou: afegir-lo a l'app de Claude a github.com/settings/installations (Repository access) i acabar la sincronització a claude.ai.
