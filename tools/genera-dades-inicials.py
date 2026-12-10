# Eina d'un sol ús: va generar els JSON inicials (proposta de textos) de data/ el 10/12/2026. NO cal tornar-la a executar: sobreescriuria els textos revisats.
import json
from pathlib import Path
R = Path("/home/claude/eltrabajoquereconecta/data")
def w(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------- site ----------
w(R/"site.json", {
 "name": "El Trabajo que Reconecta",
 "author": "Aleix Boronat",
 "publish": {"url": "https://eltrabajoquereconecta.com/", "index": False},
 "description": "Artículos y prácticas guiadas del Trabajo que Reconecta, el método de Joanna Macy para atravesar en compañía lo que nos duele del mundo.",
 "contact": {"email": "esperanza.activa@elarasocial.com"},
 "nav": [{"page": "inicio"}, {"page": "espiral"}, {"page": "metodo"}, {"library": True}, {"page": "quien-soy"}, {"page": "contacto"}],
 "library": {"slug": "biblioteca", "title": "Biblioteca", "description": "Artículos y prácticas guiadas del Trabajo que Reconecta, cada una con su fuente y su atribución."},
 "collections": {
   "articles": {"slug": "articulos", "title": "Artículos", "one": "Artículo"},
   "practices": {"slug": "practicas", "title": "Prácticas guiadas", "one": "Práctica guiada"}},
 "spiral": ["Partir de la gratitud", "Honrar nuestro dolor por el mundo", "Ver con ojos nuevos", "Seguir adelante"],
 "footer": {"text": "Artículos y prácticas guiadas para atravesar en compañía lo que nos duele del mundo.",
            "related": {"label": "Un proyecto relacionado con", "title": "Elara Social", "href": "https://elarasocial.com/"}},
 "ui": {"skip": "Saltar al contenido", "lang_label": "Elige el idioma", "menu_open": "Abrir el menú", "menu_close": "Cerrar el menú", "menu_label": "Menú principal",
        "footer_web": "La web", "footer_contact": "Contacto", "duration": "Duración", "stage": "Etapa", "warning_title": "Antes de empezar",
        "source_title": "Fuente y atribución", "source": "Fuente", "next_step": "Siguiente paso",
        "404_title": "Página no encontrada", "404_text": "Esta dirección no existe o ha cambiado. Puedes volver al inicio y seguir desde ahí.", "404_back": "Volver al inicio"}
})
w(R/"ca"/"site.json", {
 "name": "El Treball que Reconnecta",
 "description": "Articles i pràctiques guiades del Treball que Reconnecta, el mètode de Joanna Macy per travessar en companyia allò que ens fa mal del món.",
 "nav": [{"page": "inicio"}, {"page": "espiral"}, {"page": "metodo"}, {"library": True}, {"page": "quien-soy"}, {"page": "contacto"}],
 "library": {"slug": "biblioteca", "title": "Biblioteca", "description": "Articles i pràctiques guiades del Treball que Reconnecta, cadascuna amb la seva font i la seva atribució."},
 "collections": {
   "articles": {"slug": "articles", "title": "Articles", "one": "Article"},
   "practices": {"slug": "practiques", "title": "Pràctiques guiades", "one": "Pràctica guiada"}},
 "spiral": ["Partir de l'agraïment", "Honorar el nostre dolor pel món", "Veure amb ulls nous", "Seguir endavant"],
 "footer": {"text": "Articles i pràctiques guiades per travessar en companyia allò que ens fa mal del món.",
            "related": {"label": "Un projecte relacionat amb", "title": "Elara Social", "href": "https://elarasocial.com/"}},
 "ui": {"skip": "Salta al contingut", "lang_label": "Tria la llengua", "menu_open": "Obre el menú", "menu_close": "Tanca el menú", "menu_label": "Menú principal",
        "footer_web": "La web", "footer_contact": "Contacte", "duration": "Durada", "stage": "Etapa", "warning_title": "Abans de començar",
        "source_title": "Font i atribució", "source": "Font", "next_step": "Pas següent",
        "404_title": "Pàgina no trobada", "404_text": "Aquesta adreça no existeix o ha canviat. Pots tornar a l'inici i seguir des d'allà.", "404_back": "Torna a l'inici"}
})

CARE_ES = "Este trabajo toca temas que duelen: la situación del mundo, la pérdida, el miedo. Ve a tu ritmo, párate cuando lo necesites y deja de hacer cualquier práctica que te desborde. No sustituye a la psicoterapia ni al acompañamiento profesional."
CARE_CA = "Aquest treball toca temes que fan mal: la situació del món, la pèrdua, la por. Ves al teu ritme, atura't quan ho necessitis i deixa qualsevol pràctica que et desbordi. No substitueix la psicoteràpia ni l'acompanyament professional."

# ---------- castellano ----------
steps_es = [
 {"title": "Partir de la gratitud", "paragraphs": ["Empezamos por lo que sostiene la vida: lo que agradecemos y lo que nos da fuerza. Desde ahí es más fácil mirar lo difícil."]},
 {"title": "Honrar nuestro dolor por el mundo", "paragraphs": ["Damos espacio al dolor, la rabia, el miedo y la tristeza que sentimos ante lo que le pasa al mundo. Compartido y acompañado, ese dolor deja de aislarnos."]},
 {"title": "Ver con ojos nuevos", "paragraphs": ["Cambiamos la mirada: nos sabemos parte de una red de vida más amplia y descubrimos que no estamos solas ni solos."]},
 {"title": "Seguir adelante", "paragraphs": ["Pasamos a la acción desde lo que hemos sentido y visto: pasos concretos, a nuestra medida y con otras personas."]},
]
w(R/"pages"/"inicio.json", {
 "home": True, "nav_title": "Inicio", "title": "El Trabajo que Reconecta", "kicker": "El método de Joanna Macy",
 "description": "Artículos y prácticas guiadas del Trabajo que Reconecta, el método de Joanna Macy para atravesar en compañía lo que nos duele del mundo.",
 "h1": "El Trabajo que Reconecta",
 "lead": "Un camino para atravesar, en compañía, lo que nos duele del mundo y volver a la acción desde ahí.",
 "cta": {"label": "Conoce la Espiral", "path": "espiral/"},
 "sections": [
  {"type": "text", "title": "Qué es", "paragraphs": [
    "El Trabajo que Reconecta es un método que desarrolló Joanna Macy, junto con otras personas, para ayudarnos a convertir la desesperanza y el agotamiento ante las crisis sociales y ecológicas en ganas y capacidad de actuar.",
    "No pide ser optimista a la fuerza. Parte de algo más sencillo: sentir lo que nos pasa, hacerlo con otras personas y descubrir desde ahí qué queremos hacer."]},
  {"type": "steps", "title": "La Espiral, en cuatro pasos", "intro": "El Trabajo que Reconecta se recorre como una espiral: se puede volver a cada etapa las veces que haga falta.", "items": steps_es},
  {"type": "cards", "title": "Qué vas a encontrar aquí", "items": [
    {"title": "Prácticas guiadas", "paragraphs": ["Ejercicios para hacer a solas o en grupo, cada uno con su fuente, su duración y su etapa de la Espiral."]},
    {"title": "Artículos", "paragraphs": ["Reflexiones y explicaciones del método, escritas con palabras propias y con las fuentes a la vista."]},
    {"title": "Una escuela, más adelante", "paragraphs": ["Con el tiempo, un espacio para aprender el método con calma y por etapas."]}]},
  {"type": "note", "style": "care", "title": "Cuidar el ritmo", "paragraphs": [CARE_ES]},
  {"type": "cta", "title": "¿Hablamos?", "paragraphs": ["Si quieres saber más o proponer una colaboración, escríbeme."], "path": "contacto/", "button": "Ir a contacto"}]})
w(R/"pages"/"espiral.json", {
 "title": "La Espiral", "kicker": "El camino",
 "description": "Las cuatro etapas de la Espiral del Trabajo que Reconecta: gratitud, dolor por el mundo, ver con ojos nuevos y seguir adelante.",
 "lead": "Cuatro etapas que se recorren en orden y a las que se puede volver las veces que haga falta.",
 "sections": [
  {"type": "steps", "items": steps_es},
  {"type": "text", "title": "Cómo usarla", "paragraphs": [
    "No hace falta hacerla de principio a fin ni en una sola vez. Cada práctica de esta web indica a qué etapa pertenece, para que puedas elegir según cómo estés hoy.",
    "Si una etapa te pesa, puedes quedarte en la anterior o hacer una pausa. La espiral no tiene prisa."]},
  {"type": "note", "style": "care", "title": "Cuidar el ritmo", "paragraphs": [CARE_ES]}]})
w(R/"pages"/"metodo.json", {
 "title": "El método", "kicker": "Origen y atribución",
 "description": "Qué es el Trabajo que Reconecta, quién lo desarrolló y cómo se cita su origen en esta web.",
 "lead": "De dónde viene este trabajo y cómo lo cuidamos al compartirlo.",
 "sections": [
  {"type": "text", "title": "Origen", "paragraphs": [
    "El Trabajo que Reconecta lo desarrolló Joanna Macy, junto con otras personas, a partir de los años setenta del siglo XX. Reúne prácticas de grupo para sentir y compartir lo que nos provoca la situación del mundo, y para pasar de ahí a la acción.",
    "[Per confirmar: nombres de quienes lo han desarrollado junto a Macy, obras de referencia y datos biográficos, verificados uno a uno antes de publicar]"]},
  {"type": "text", "title": "Cómo lo citamos", "paragraphs": [
    "Cada práctica guiada indica su fuente y a quién se atribuye. Las explicaciones están escritas con palabras propias y solo se cita en frases cortas y con la fuente.",
    "Esta web no es la web oficial del método ni habla en nombre de Joanna Macy ni de otras organizaciones."]},
  {"type": "note", "style": "care", "title": "Un trabajo sensible al trauma", "paragraphs": [CARE_ES]}]})
w(R/"pages"/"quien-soy.json", {
 "title": "Quién soy", "kicker": "Aleix Boronat",
 "description": "Aleix Boronat, terapeuta gestalt, facilitador del Trabajo que Reconecta y profesor de mindfulness.",
 "lead": "Quien acompaña estas prácticas y escribe estos artículos.",
 "sections": [
  {"type": "text", "paragraphs": [
    "Soy Aleix Boronat. Acompaño procesos personales y de grupo como terapeuta gestalt y facilito el Trabajo que Reconecta.",
    "También enseño y acompaño mindfulness. Me he formado con Jack Kornfield y Tara Brach y, en mindfulness sensible al trauma, sigo la línea de David A. Treleaven y Willoughby Britton.",
    "Esta web es un proyecto propio, relacionado con Elara Social."]}]})
w(R/"pages"/"contacto.json", {
 "title": "Contacto", "kicker": "Escríbeme",
 "description": "Cómo contactar con El Trabajo que Reconecta: por correo electrónico, para saber más o proponer una colaboración.",
 "lead": "Si quieres saber más, comentarme algo sobre una práctica o proponer una colaboración, escríbeme.",
 "sections": [{"type": "cta", "title": "Correo electrónico", "paragraphs": ["Esta es la dirección de contacto de la web."], "href": "mailto:esperanza.activa@elarasocial.com", "button": "esperanza.activa@elarasocial.com"}]})

# ---------- català ----------
steps_ca = [
 {"title": "Partir de l'agraïment", "paragraphs": ["Comencem per allò que sosté la vida: el que agraïm i el que ens dona força. Des d'aquí és més fàcil mirar allò difícil."]},
 {"title": "Honorar el nostre dolor pel món", "paragraphs": ["Fem lloc al dolor, la ràbia, la por i la tristesa que sentim davant del que li passa al món. Compartit i acompanyat, aquest dolor deixa d'aïllar-nos."]},
 {"title": "Veure amb ulls nous", "paragraphs": ["Canviem la mirada: ens sabem part d'una xarxa de vida més àmplia i descobrim que no estem sols ni soles."]},
 {"title": "Seguir endavant", "paragraphs": ["Passem a l'acció des d'allò que hem sentit i vist: passos concrets, a la nostra mida i amb altres persones."]},
]
w(R/"ca"/"pages"/"inicio.json", {
 "home": True, "nav_title": "Inicio", "title": "El Treball que Reconnecta", "kicker": "El mètode de Joanna Macy",
 "description": "Articles i pràctiques guiades del Treball que Reconnecta, el mètode de Joanna Macy per travessar en companyia allò que ens fa mal del món.",
 "h1": "El Treball que Reconnecta",
 "lead": "Un camí per travessar, en companyia, allò que ens fa mal del món i tornar a l'acció des d'aquí.",
 "cta": {"label": "Coneix l'Espiral", "path": "ca/espiral/"},
 "sections": [
  {"type": "text", "title": "Què és", "paragraphs": [
    "El Treball que Reconnecta és un mètode que va desenvolupar Joanna Macy, amb altres persones, per ajudar-nos a convertir la desesperança i l'esgotament davant de les crisis socials i ecològiques en ganes i capacitat d'actuar.",
    "No demana ser optimista a la força. Parteix d'una cosa més senzilla: sentir el que ens passa, fer-ho amb altres persones i descobrir des d'aquí què volem fer."]},
  {"type": "steps", "title": "L'Espiral, en quatre passos", "intro": "El Treball que Reconnecta es recorre com una espiral: es pot tornar a cada etapa les vegades que calgui.", "items": steps_ca},
  {"type": "cards", "title": "Què hi trobaràs", "items": [
    {"title": "Pràctiques guiades", "paragraphs": ["Exercicis per fer sol o en grup, cadascun amb la seva font, la seva durada i la seva etapa de l'Espiral."]},
    {"title": "Articles", "paragraphs": ["Reflexions i explicacions del mètode, escrites amb paraules pròpies i amb les fonts a la vista."]},
    {"title": "Una escola, més endavant", "paragraphs": ["Amb el temps, un espai per aprendre el mètode amb calma i per etapes."]}]},
  {"type": "note", "style": "care", "title": "Cuidar el ritme", "paragraphs": [CARE_CA]},
  {"type": "cta", "title": "Parlem?", "paragraphs": ["Si vols saber-ne més o proposar una col·laboració, escriu-me."], "path": "ca/contacte/", "button": "Ves a contacte"}]})

w(R/"ca"/"pages"/"espiral.json", {
 "slug": "espiral", "title": "L'Espiral", "kicker": "El camí",
 "description": "Les quatre etapes de l'Espiral del Treball que Reconnecta: agraïment, dolor pel món, veure amb ulls nous i seguir endavant.",
 "lead": "Quatre etapes que es recorren en ordre i a les quals es pot tornar les vegades que calgui.",
 "sections": [
  {"type": "steps", "items": steps_ca},
  {"type": "text", "title": "Com fer-la servir", "paragraphs": [
    "No cal fer-la de dalt a baix ni d'una sola vegada. Cada pràctica d'aquesta web indica a quina etapa pertany, perquè puguis triar segons com estiguis avui.",
    "Si una etapa et pesa, pots quedar-te en l'anterior o fer una pausa. L'espiral no té pressa."]},
  {"type": "note", "style": "care", "title": "Cuidar el ritme", "paragraphs": [CARE_CA]}]})
w(R/"ca"/"pages"/"metodo.json", {
 "slug": "metode", "title": "El mètode", "kicker": "Origen i atribució",
 "description": "Què és el Treball que Reconnecta, qui el va desenvolupar i com es cita el seu origen en aquesta web.",
 "lead": "D'on ve aquest treball i com el cuidem en compartir-lo.",
 "sections": [
  {"type": "text", "title": "Origen", "paragraphs": [
    "El Treball que Reconnecta el va desenvolupar Joanna Macy, amb altres persones, a partir dels anys setanta del segle XX. Reuneix pràctiques de grup per sentir i compartir el que ens provoca la situació del món, i per passar d'aquí a l'acció.",
    "[Per confirmar: noms de qui l'ha desenvolupat amb Macy, obres de referència i dades biogràfiques, verificats un a un abans de publicar]"]},
  {"type": "text", "title": "Com el citem", "paragraphs": [
    "Cada pràctica guiada indica la seva font i a qui s'atribueix. Les explicacions estan escrites amb paraules pròpies i només es cita en frases curtes i amb la font.",
    "Aquesta web no és la web oficial del mètode ni parla en nom de Joanna Macy ni d'altres organitzacions."]},
  {"type": "note", "style": "care", "title": "Un treball sensible al trauma", "paragraphs": [CARE_CA]}]})
w(R/"ca"/"pages"/"quien-soy.json", {
 "slug": "qui-soc", "title": "Qui sóc", "kicker": "Aleix Boronat",
 "description": "Aleix Boronat, terapeuta gestalt, facilitador del Treball que Reconnecta i professor de mindfulness.",
 "lead": "Qui acompanya aquestes pràctiques i escriu aquests articles.",
 "sections": [
  {"type": "text", "paragraphs": [
    "Sóc l'Aleix Boronat. Acompanyo processos personals i de grup com a terapeuta gestalt i facilito el Treball que Reconnecta.",
    "També ensenyo i acompanyo mindfulness. M'he format amb Jack Kornfield i Tara Brach i, en mindfulness sensible al trauma, segueixo la línia de David A. Treleaven i Willoughby Britton.",
    "Aquesta web és un projecte propi, relacionat amb Elara Social."]}]})
w(R/"ca"/"pages"/"contacto.json", {
 "slug": "contacte", "title": "Contacte", "kicker": "Escriu-me",
 "description": "Com contactar amb El Treball que Reconnecta: per correu electrònic, per saber-ne més o proposar una col·laboració.",
 "lead": "Si vols saber-ne més, comentar-me alguna cosa sobre una pràctica o proposar una col·laboració, escriu-me.",
 "sections": [{"type": "cta", "title": "Correu electrònic", "paragraphs": ["Aquesta és l'adreça de contacte de la web."], "href": "mailto:esperanza.activa@elarasocial.com", "button": "esperanza.activa@elarasocial.com"}]})
