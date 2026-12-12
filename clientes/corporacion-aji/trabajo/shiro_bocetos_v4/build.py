# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from parts import *
from defs import all_defs
from pieces_c import hero, c_post_symbol
from pieces_c2 import carousel, stories, reel_scenes, SCENES, volante_front_symbol, volante_back, svg
from pieces_ab import a_post, a_story, a_hook, b_post, b_story, b_hook

OUT = sys.argv[1]

# ------------------------------------------------------------------ contraste WCAG
def lum(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)
def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)
def crow(fg, bg, uso, large_only=False):
    r = cr(fg, bg)
    ok = r >= 4.5 or (large_only and r >= 3)
    estado = ("AA texto normal" if r >= 4.5 else ("AA solo texto grande (≥ 24 px)" if r >= 3 else "No apto para texto: solo decorativo"))
    return (f'<tr><td><span class="sw" style="background:{bg}"><b style="color:{fg}">Aa</b></span></td><td>{fg} sobre {bg}</td>'
            f'<td class="num">{r:.2f}:1</td><td>{estado}</td><td>{uso}</td></tr>'.replace(".", ",", 0))

def fmt(r):  # coma decimal
    return f"{r:.2f}".replace(".", ",")

def crow2(fg, bg, uso):
    r = cr(fg, bg)
    estado = ("Cumple AA (texto normal)" if r >= 4.5 else ("AA solo para texto grande (≥ 24 px o 19 px negrita)" if r >= 3 else "No apto para texto; solo decorativo"))
    cls = "ok" if r >= 4.5 else ("mid" if r >= 3 else "no")
    return (f'<tr><td><span class="sw" style="background:{bg}"><b style="color:{fg}">Aa</b></span></td><td><code>{fg}</code> sobre <code>{bg}</code></td>'
            f'<td class="num {cls}">{fmt(r)}:1</td><td>{estado}</td><td>{uso}</td></tr>')

def swatches(items):
    return '<ul class="pal">' + "".join(f'<li><span style="background:{h}"></span><b>{n}</b><code>{h}</code></li>' for n, h in items) + '</ul>'

# ------------------------------------------------------------------ maquetas de celular
STATUS = ('<div class="sb"><span>9:41</span><span class="sbi"><svg viewBox="0 0 20 12"><use href="#i-signal"/></svg>'
          '<svg viewBox="0 0 18 12"><use href="#i-wifi"/></svg><svg viewBox="0 0 28 13" class="bt"><use href="#i-batt"/></svg></span></div>')
AV = '<svg class="av" viewBox="0 0 32 32" aria-hidden="true"><use href="#lg-fav-word"/></svg>'
def ic(i, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{i}"/></svg>'

def ig_post(media_svg, caption_html):
    return (f'<div class="phone ig"><div class="screen">{STATUS}'
            f'<div class="ig-bar">{ic("back")}<b>Publicaciones</b><span></span></div>'
            f'<div class="ig-head">{AV}<div><b>importacioneschinaaji</b><small>Cuenta de ejemplo</small></div>{ic("more")}</div>'
            f'<div class="ig-media">{media_svg}</div>'
            f'<div class="ig-act"><span class="liked">{ic("heart")}</span>{ic("comment")}{ic("send")}<span class="sp"></span>{ic("save")}</div>'
            f'<div class="ig-cap"><p class="likes">Me gusta</p>{caption_html}</div>'
            f'<nav class="ig-nav">{ic("home")}{ic("search")}{ic("plus")}{ic("reels")}{ic("user")}</nav></div></div>')

def story_phone(media_svg, n, total=3, label=""):
    segs = "".join(f'<i class="{"on" if k < n else ("cur" if k == n else "")}"></i>' for k in range(total))
    return (f'<figure class="pfig"><div class="phone st"><div class="screen s916">{media_svg}'
            f'<div class="st-top"><div class="segs">{segs}</div><div class="st-user">{AV}<b>importacioneschinaaji</b><small>ahora</small><span class="sp"></span>{ic("more")}</div></div>'
            f'<div class="st-bot"><span class="reply">Enviar mensaje</span>{ic("heart-o")}{ic("send")}</div>'
            f'</div></div><figcaption>{label}</figcaption></figure>')

# ------------------------------------------------------------------ reel
def reel_block():
    scenes = reel_scenes()
    items = []
    for i, (svgbody, (s, e, tc, txt, voz)) in enumerate(zip(scenes, SCENES)):
        items.append(f'<figure class="scene sc{i}"><svg class="art" viewBox="0 0 1080 1920" role="img" aria-label="Escena {tc}: {esc(txt)}. Voz: {esc(voz)}">{svgbody}</svg>'
                     f'<p class="sub">{voz}</p><figcaption><b>{tc}</b> {voz}</figcaption></figure>')
    rows = "".join(f'<li data-i="{i}"><b>{tc}</b><span>{txt}</span><em>{voz}</em></li>' for i, (s, e, tc, txt, voz) in enumerate(SCENES))
    return (f'<div class="reel" id="reel"><div class="reel-ph"><div class="phone st"><div class="screen s916"><div class="scenes">{"".join(items)}</div>'
            f'<div class="rl-ui"><b class="rl-t">Reels</b><div class="rl-side">{ic("heart-o")}{ic("comment")}{ic("send")}{ic("more")}</div>'
            f'<div class="rl-user">{AV}<b>importacioneschinaaji</b></div><div class="rl-audio"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-music"/></svg>Firma sonora: cinta «rrrip» + sello «tac»</div></div>'
            f'<div class="prog"><i></i></div></div></div>'
            f'<div class="ctrl"><button type="button" class="btn" id="rp" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-pause"/></svg><span>Pausar</span></button>'
            f'<button type="button" class="btn ghost" id="rs" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-grid"/></svg><span>Ver como tira</span></button>'
            f'<output id="tc" class="tc">0:00 / 0:30</output></div></div>'
            f'<ol class="guion" id="guion">{rows}</ol></div>')

def reel_css():
    css = []
    pct = lambda t: t / 30 * 100
    for i, (s, e, *_r) in enumerate(SCENES):
        a, b = pct(s), pct(e)
        if i == 0:
            kf = f"0%{{opacity:1}}{b-.6:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}"
        elif e == 30:
            kf = f"0%,{a:.2f}%{{opacity:0}}{a+.6:.2f}%,100%{{opacity:1}}"
        else:
            kf = f"0%,{a:.2f}%{{opacity:0}}{a+.6:.2f}%{{opacity:1}}{b-.6:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}"
        css.append(f"@keyframes sc{i}{{{kf}}}.reel .sc{i}{{animation:sc{i} 30s linear infinite}}")
    css.append("@keyframes drop{0%{transform:translateY(-560px) scale(1.18);animation-timing-function:cubic-bezier(.3,0,.6,1)}3.4%{transform:none}100%{transform:none}}")
    css.append("@keyframes drop2{0%,10%{transform:translateY(-700px) rotate(-14deg);animation-timing-function:cubic-bezier(.3,0,.6,1)}13.6%{transform:none}100%{transform:none}}")
    css.append("@keyframes slam{0%,20.4%{transform:scale(1.9);opacity:0}22.6%{transform:scale(.96);opacity:1}23.4%,100%{transform:none;opacity:1}}")
    css.append("@keyframes print{0%,70%{transform:translateY(520px)}80%,100%{transform:none}}")
    css.append("@keyframes slap{0%,83.6%{transform:scale(1.3) rotate(7deg);opacity:0}86.4%{transform:scale(.98);opacity:1}87.4%,100%{transform:none;opacity:1}}")
    css.append("@keyframes prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}")
    css.append(".reel .anim{transform-box:fill-box;transform-origin:center}.reel .drop{animation:drop 30s infinite}.reel .drop2{animation:drop2 30s infinite}.reel .slam{animation:slam 30s infinite}.reel .print{animation:print 30s infinite}.reel .slap{animation:slap 30s infinite}")
    return "".join(css)

# ------------------------------------------------------------------ contenido
def page():
    car = carousel()
    sto = stories()
    defs = all_defs(c_post_symbol() + volante_front_symbol())
    post_use = '<svg class="art" viewBox="0 0 1080 1350" role="img" aria-label="Post 4:5 del concepto C: etiqueta de despacho sobre caja kraft. Vendemos por cajón y por docena; sello POR TALENTO sobre POR CAJÓN y POR DOCENA tachados. Remite: Importaciones China AJI. Destino: TÚ. Contenido: 1 puesto en Ventas o Almacén. Sueldo por encima del mercado. Lunes a sábado. Te damos todos los detalles en la entrevista. Haz tu pedido… de trabajo: WhatsApp 966 378 988. Código AJI-FB."><use href="#c-post"/></svg>'
    caption = ('<p><b>importacioneschinaaji</b> Vendemos por cajón y por docena… y contratamos por talento.</p>'
               '<p>En Importaciones China AJI buscamos personas para Almacén, Ventas mayorista y Mostrador. Sueldo por encima del mercado, de lunes a sábado. Te damos todos los detalles en la entrevista. … <span class="more">más</span></p>')
    slides = "".join(f'<li class="slide" id="sl{i+1}"><div class="sl-in">{s}</div><p><b>{t}</b></p></li>' for i, (t, s) in enumerate(car))
    stories_html = "".join(story_phone(s, i, 3, t) for i, (t, s) in enumerate(sto))

    wa_msg = ('📦 Vendemos por cajón y por docena… y contratamos por talento.\n\nImportaciones China AJI busca:\n• Almacén: auxiliar y encargado(a)\n• Ventas: asesor(a) mayorista y vendedor(a) de mostrador\n\n'
              '💰 Sueldo por encima del mercado\n🗓️ Lunes a sábado\nTe damos todos los detalles en la entrevista.\nNo necesitas saber chino. [PC]\n\n👉 Haz tu pedido… de trabajo: escribe AJI-WA y el puesto al WhatsApp 966 378 988\nSi conoces a alguien que busca chamba, reenvíale este mensaje.')
    wa_html = esc(wa_msg).replace("\n", "<br>").replace("[PC]", '<span class="pc">por confirmar</span>')
    wa_phone = (f'<div class="phone wa"><div class="screen">{STATUS}<div class="wa-bar">{ic("back")}{AV}<div><b>Importaciones China AJI</b><small>Cuenta de empresa</small></div></div>'
                f'<div class="wa-body"><div class="bub in"><div class="bimg"><svg class="art" viewBox="0 0 1050 1490" role="img" aria-label="Volante A5 digital (tiro) adjunto"><use href="#vol-front"/></svg></div><p>{wa_html}</p><time>10:00</time></div>'
                f'<div class="bub out"><p>AJI-WA · Almacén</p><time>10:04 <svg viewBox="0 0 24 14" aria-hidden="true"><use href="#i-check2"/></svg></time></div>'
                f'<p class="wa-note">Respuesta de ejemplo: así llega el código de canal.</p></div>'
                f'<div class="wa-in"><span>Mensaje</span>{ic("cam")}<span class="mic">{ic("mic")}</span></div></div></div>')

    # fichas de diseño
    fichaC = (swatches([("Rojo AJI", "#D62828"), ("Kraft", "#C99A62"), ("Negro tinta", "#231F1C"), ("Papel etiqueta", "#FAF3E6"), ("Blanco térmico", "#F7F7F5")]) +
              '<table class="ct"><thead><tr><th>Muestra</th><th>Par</th><th>Contraste</th><th>Resultado</th><th>Uso en la pieza</th></tr></thead><tbody>' +
              crow2("#FFFFFF", "#D62828", "Barra de WhatsApp, texto de la cinta") + crow2("#231F1C", "#FAF3E6", "Datos de la etiqueta") +
              crow2("#A81E1E", "#FAF3E6", "Destacados en rojo sobre papel (rojo oscuro)") + crow2("#D62828", "#FAF3E6", "«TÚ» y sello: solo tamaño grande") +
              crow2("#231F1C", "#C99A62", "Titular esténcil sobre kraft (no datos)") + crow2("#231F1C", "#F7F7F5", "Ticket térmico") + '</tbody></table>')
    fichaA = (swatches([("Amarillo cartulina", "#FFD23F"), ("Rojo AJI", "#D62828"), ("Negro plumón", "#231F1C"), ("Hoja blanca", "#FFFDF7")]) +
              '<table class="ct"><thead><tr><th>Muestra</th><th>Par</th><th>Contraste</th><th>Resultado</th><th>Uso en la pieza</th></tr></thead><tbody>' +
              crow2("#231F1C", "#FFD23F", "«¡CHAMBA YA!» y titulares sobre cartulina") + crow2("#FFFFFF", "#D62828", "Texto de la cinta y barra de WhatsApp") +
              crow2("#231F1C", "#FFFDF7", "Datos en la hoja limpia") + crow2("#D62828", "#FFD23F", "Solo subrayados del plumón; nunca texto") + '</tbody></table>')
    fichaB = (swatches([("Crema", "#FBF5EC"), ("Kraft limpio", "#C99A62"), ("Rojo AJI", "#D62828"), ("Verde ají", "#3FA535"), ("Negro tinta", "#231F1C")]) +
              '<table class="ct"><thead><tr><th>Muestra</th><th>Par</th><th>Contraste</th><th>Resultado</th><th>Uso en la pieza</th></tr></thead><tbody>' +
              crow2("#231F1C", "#FBF5EC", "Titular y datos") + crow2("#D62828", "#FBF5EC", "«con AJI» (titular grande)") + crow2("#A81E1E", "#FFFDF7", "Sueldo en la tarjeta") +
              crow2("#231F1C", "#D8B583", "Palabras rotuladas en las cajas") + crow2("#3FA535", "#FBF5EC", "Planta de ají: solo ilustración") + '</tbody></table>')

    people_cards = "".join(
        f'<figure class="pcard"><svg viewBox="0 0 {PEOPLE[k].get("vw",200)} 400" role="img" aria-label="{PEOPLE_INFO[k][0]}: {PEOPLE_INFO[k][1]}"><use href="#p-{k}"/></svg>'
        f'<figcaption><b>{PEOPLE_INFO[k][0]}</b>{PEOPLE_INFO[k][1]}</figcaption></figure>' for k in ["aux1", "aux2", "enc", "ven", "mos"])

    qr_big = qr_svg(0, 0, 240).replace('<svg x="0" y="0" width="240" height="240"', '<svg class="qrbig" width="240" height="240"')

    H = []
    H.append(f'''<!doctype html>
<html lang="es-PE">
<head>
<meta charset="utf-8">
<title>AJI · Bocetos convocatoria v4</title>
<meta name="claude:search" content="Bocetos v4 convocatoria Ventas y Almacén Importaciones China AJI: pieza estrella caja kraft, carrusel, historias, reel animado, volante A5, conceptos A y B, fichas de diseño">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@800&family=Big+Shoulders+Stencil+Display:wght@800;900&family=IBM+Plex+Mono:wght@500;600;700&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,600&family=Nunito:wght@800;900&family=Permanent+Marker&display=swap">
<style>{CSS}{reel_css()}</style>
</head>
<body>
{defs}
<a class="skip" href="#c">Ir al concepto C</a>
<header class="cover">
  <div class="wrap cover-grid">
    <div class="cover-txt">
      <p class="kick">Importaciones China AJI · Convocatoria Ventas y Almacén</p>
      <h1>El aviso viaja como la mercadería</h1>
      <p class="lead">Bocetos v4 de la campaña, con las decisiones de Izumi del 12/12: el aviso dice lo justo (sueldo por encima del mercado, lunes a sábado y WhatsApp) y <b>todo lo demás se cuenta en la entrevista</b>.</p>
      <ul class="meta"><li>Diseño: Shiro</li><li>Copy: brief v2 de Neko + regla del 12/12</li><li>12/12/2026 · v4</li></ul>
      <nav class="toc" aria-label="Secciones"><a href="#c">C · recomendado</a><a href="#a">A · ¡Chamba YA!</a><a href="#b">B · Crece con AJI</a><a href="#personas">Personas</a><a href="#ficha">Fichas y comparativa</a></nav>
    </div>
    <figure class="hero">
      <div class="hero-d">{hero()}</div>
      <div class="hero-m">{post_use.replace('class="art"', 'class="art"', 1)}</div>
      <figcaption>Pieza estrella del concepto C: la etiqueta de despacho <b>es</b> el aviso.</figcaption>
    </figure>
  </div>
</header>
<main>
<section class="wrap resumen" aria-labelledby="rs-t">
  <h2 id="rs-t" class="sr">Resumen ejecutivo</h2>
  <ol>
    <li><b>Recomendación:</b> C «Por cajón, por docena… y por talento» como campaña principal y A como versión táctica (puerta y WhatsApp).</li>
    <li><b>Tres datos y una promesa:</b> «Sueldo por encima del mercado» (sin monto), «Lunes a sábado» (sin horas) y WhatsApp 966 378 988. Todo lo demás: <i>«Te damos todos los detalles en la entrevista»</i>.</li>
    <li><b>Listas para publicar:</b> ya no hay campos en blanco. Solo cuatro frases opcionales llevan la marca <span class="pc">por confirmar</span>.</li>
    <li><b>Sin planilla ni dueños:</b> ninguna pieza menciona planilla, CTS ni gratificación, y los dueños no aparecen en ninguna pieza.</li>
  </ol>
</section>

<section id="c" class="concept cC" aria-labelledby="c-t">
  <div class="wrap">
    <header class="chead"><span class="badge">Recomendado</span><p class="ck">Concepto C</p><h2 id="c-t">Por cajón, por docena… y por talento</h2>
    <p>Cada pieza es un objeto del despacho: caja, cinta, sello, etiqueta, ticket. Quien postula no lee un aviso: <b>recibe un pedido</b>.</p></header>

    <div class="duo">
      {ig_post(post_use, caption)}
      <div class="notes">
        <h3>Post 4:5 · Facebook e Instagram</h3>
        <p class="sz">1080 × 1350 px · código <b>AJI-FB</b> en el código de barras (capa aparte para AJI-IG, AJI-WA, AJI-QR)</p>
        <ul class="ticks">
          <li><b>Vista cenital</b> de la caja; luz desde arriba a la izquierda y sombras hacia abajo a la derecha en todos los objetos.</li>
          <li><b>La etiqueta ocupa más área que el titular</b>: regla de Neko para que el chiste no se coma el dato.</li>
          <li><b>El sello «POR TALENTO»</b> va torcido 7°, con tinta irregular, sobre «POR CAJÓN / POR DOCENA» tachados a plumón.</li>
          <li>La <b>cinta roja</b> es semitransparente, con brillo, arrugas y corte dentado; pasa por debajo de la etiqueta.</li>
          <li>Si se fotografía: caja real + etiqueta impresa (10 × 15 cm) + sello de goma. Este boceto es el plan B ilustrado.</li>
        </ul>
        <div class="okbox"><b>Lista para publicar</b> La etiqueta lleva solo lo confirmado: sueldo por encima del mercado, lunes a sábado y WhatsApp. El resto se cuenta en la entrevista.</div>
      </div>
    </div>

    <h3 class="sub-h">Carrusel «Abre la caja» · 5 láminas 4:5</h3>
    <p class="sz">Desliza la tira: de la caja cerrada a la etiqueta del CTA. Código <b>AJI-IG</b>.</p>
    <div class="car-wrap">
      <ul class="car" id="car" tabindex="0" aria-label="Carrusel de 5 láminas; desliza horizontalmente">{slides}</ul>
      <div class="car-ctrl"><button type="button" class="btn ghost" data-dir="-1" aria-label="Lámina anterior">{ic("back")}</button><button type="button" class="btn ghost flip" data-dir="1" aria-label="Lámina siguiente">{ic("back")}</button></div>
    </div>

    <h3 class="sub-h">Historias 9:16 · Instagram, Facebook y estados</h3>
    <p class="sz">1080 × 1920 px. Sin texto en el 15 % superior ni inferior (ahí va la interfaz de la red).</p>
    <div class="stories">{stories_html}</div>
  </div>

  <div class="reel-band">
    <div class="wrap">
      <h3 class="sub-h">Vista previa animada del reel · 30 s</h3>
      <p class="sz">Guion de Neko (versión principal, gancho G1). La animación recorre las 7 escenas con el texto en pantalla y los subtítulos. Con «reducir movimiento» activo se muestra como tira estática.</p>
      {reel_block()}
    </div>
  </div>

  <div class="wrap">
    <h3 class="sub-h">Difusión: WhatsApp y volante A5</h3>
    <div class="duo wa-duo">
      {wa_phone}
      <div class="wall" aria-label="Volante A5 pegado en una cortina metálica">
        <figure class="sheet s1"><svg class="art" viewBox="0 0 1050 1490" role="img" aria-label="Volante A5, tiro: caja kraft, cinta roja, sello POR TALENTO, etiqueta con DESTINO: TÚ, puestos en Almacén y Ventas, sueldo por encima del mercado, lunes a sábado, te damos todos los detalles en la entrevista, QR a WhatsApp con código AJI-QR y número 966 378 988."><use href="#vol-front"/></svg><figcaption>Tiro</figcaption></figure>
        <figure class="sheet s2">{svg(1050, 1490, volante_back(), "Volante A5, retiro: ticket térmico largo con el detalle del pedido: auxiliar de almacén, encargado(a) de almacén, asesor(a) de ventas mayorista y vendedor(a) de mostrador; sueldo por encima del mercado; lunes a sábado; te damos todos los detalles en la entrevista; WhatsApp 966 378 988.")}<figcaption>Retiro</figcaption></figure>
      </div>
    </div>
    <p class="sz">Volante: 148 × 210 mm + 3 mm de sangrado, tiro y retiro, PDF de imprenta; PNG 1080 × 1528 px del tiro para WhatsApp. QR de 4,7 cm de lado en el A5 (mínimo pedido: 2,5 cm).</p>
  </div>
</section>

<section id="a" class="concept cA" aria-labelledby="a-t">
  <div class="wrap">
    <header class="chead"><span class="badge alt">Táctico</span><p class="ck">Concepto A</p><h2 id="a-t">¡Chamba YA!</h2>
    <p>El cartel de la puerta, ahora en tu celular. Composición <b>en diagonal</b>: las cintas cruzan en X y el ojo baja del «YA» a la hoja con los datos.</p></header>
    <div class="a-grid">
      <figure class="art-card a1">{a_post()}<figcaption><b>Post 4:5</b> Cintas «¡SE BUSCA!» en X; datos en hoja limpia.</figcaption></figure>
      <figure class="art-card a2">{a_story()}<figcaption><b>Historia 9:16</b> Cartulina sobre cortina metálica.</figcaption></figure>
      <figure class="art-card a3">{a_hook()}<figcaption><b>Gancho de reel · 0–3 s</b> Una mano pega la cinta.</figcaption></figure>
    </div>
    <p class="note-q">Nota de uso: «YA» se mantiene solo mientras haya ingreso cercano; nunca se añade «urgente».</p>
  </div>
</section>

<section id="b" class="concept cB" aria-labelledby="b-t">
  <div class="wrap">
    <header class="chead"><span class="badge alt2">Institucional</span><p class="ck">Concepto B</p><h2 id="b-t">Crece con AJI</h2>
    <p>Cada caja es un escalón. Composición <b>en escalera</b>: las piezas suben de izquierda a derecha, igual que las cajas.</p></header>
    <div class="b-grid">
      <figure class="art-card b1">{b_hook()}<figcaption><b>Gancho de reel · 0–3 s</b> Manos con guantes apilan cajas.</figcaption></figure>
      <figure class="art-card b2">{b_story()}<figcaption><b>Historia 9:16</b> La cuarta caja cae sobre la pila.</figcaption></figure>
      <figure class="art-card b3">{b_post()}<figcaption><b>Post 4:5</b> Escalera de cajas; el ají brota arriba.</figcaption></figure>
    </div>
    <p class="note-q">Nota de uso: «Crecer» habla de aprender el negocio, no de ascensos; la pieza no promete línea de carrera.</p>
  </div>
</section>

<section id="personas" class="wrap block" aria-labelledby="p-t">
  <h2 id="p-t">Personas ilustradas</h2>
  <p>Figuras geométricas con carácter: distintas edades, géneros y tonos de piel, sin clichés. En almacén, todas con <b>chaleco de alta visibilidad, guantes y zapatos de seguridad</b> y carga en postura segura. Si luego se usan fotos reales del equipo, solo con autorización de uso de imagen (Ley N.° 29733). Los dueños no aparecen en ninguna pieza.</p>
  <div class="people">{people_cards}</div>
</section>

<section id="qr" class="wrap block qr-sec" aria-labelledby="q-t">
  {qr_big}
  <div>
    <h2 id="q-t">QR real y verificado</h2>
    <p>Abre <code>https://wa.me/51966378988</code> (WhatsApp 966 378 988). Generado con la librería <b>segno</b> (nivel de corrección M) y comprobado al decodificarlo con <b>OpenCV</b>: desde el PNG de origen y desde una captura del volante dentro de esta página.</p>
    <p>Antes de imprimir: probarlo con 3 celulares (plan de difusión, checklist). Opcional: usar <code>https://wa.me/51966378988?text=AJI-QR</code> para que el código de canal llegue escrito solo.</p>
  </div>
</section>

<section id="ficha" class="wrap block" aria-labelledby="f-t">
  <h2 id="f-t">Fichas de diseño</h2>
  <div class="fichas">
    <article class="ficha"><h3>C · Por cajón, por docena… y por talento</h3>{fichaC}
      <dl><dt>Tipografías</dt><dd><span class="f-st">Big Shoulders Stencil Display 900</span> titulares y sello · <span class="f-mono">IBM Plex Mono 600–700</span> datos y ticket · <span class="f-sans">IBM Plex Sans 600–700</span> campos y cuerpo.</dd>
      <dt>Grilla</dt><dd>Post 4:5 con margen de 66 px (6 %); etiqueta en 88 % del ancho y 62 % del alto; titular y sello en la franja superior (35 %).</dd>
      <dt>Formatos</dt><dd>Post 1080 × 1350 · carrusel 5 × 1080 × 1350 · historias y reel 1080 × 1920 · volante A5 · etiqueta 10 × 15 cm y ticket de 80 mm para grabar.</dd></dl></article>
    <article class="ficha"><h3>A · ¡Chamba YA!</h3>{fichaA}
      <dl><dt>Tipografías</dt><dd><span class="f-an">Anton</span> titulares · <span class="f-mk">Permanent Marker</span> solo para «YA» · <span class="f-sans">IBM Plex Sans</span> datos.</dd>
      <dt>Grilla</dt><dd>Diagonales a ±27°; cruce de cintas en el tercio superior; hoja de datos en el 47 % inferior, sin cinta encima.</dd>
      <dt>Formatos</dt><dd>Post 1080 × 1350 · historia y reel 1080 × 1920 · afiche A3/A4 para la puerta.</dd></dl></article>
    <article class="ficha"><h3>B · Crece con AJI</h3>{fichaB}
      <dl><dt>Tipografías</dt><dd><span class="f-nun">Nunito 900</span> titular y cajas · <span class="f-sans">IBM Plex Sans</span> datos · <span class="f-mono">IBM Plex Mono</span> teléfono.</dd>
      <dt>Grilla</dt><dd>4 columnas de 236 px; cada escalón sube 196 px; titular y tarjeta en el triángulo libre superior izquierdo.</dd>
      <dt>Formatos</dt><dd>Post 1080 × 1350 · historia y reel 1080 × 1920.</dd></dl></article>
  </div>

  <h3 class="sub-h">Formatos de exportación (plan de difusión de Neko, 7.1)</h3>
  <div class="tw"><table class="tbl">
    <thead><tr><th>Canal</th><th>Pieza</th><th>Formato</th><th>Exportación</th><th>Nota de diseño</th></tr></thead>
    <tbody>
      <tr><td>Facebook e Instagram (feed y grupos)</td><td>Post</td><td>4:5</td><td>1080 × 1350 px, PNG</td><td>Código de canal en el código de barras (capa aparte)</td></tr>
      <tr><td>Instagram y Facebook</td><td>Carrusel</td><td>4:5</td><td>5 × 1080 × 1350 px</td><td>Misma retícula en las 5 láminas</td></tr>
      <tr><td>Historias y estados de WhatsApp</td><td>H1–H3</td><td>9:16</td><td>1080 × 1920 px</td><td>Sin texto en el 15 % superior ni inferior</td></tr>
      <tr><td>Reels y TikTok</td><td>Reel 30 s</td><td>9:16</td><td>1080 × 1920 px, MP4 H.264, 30 fps</td><td>Subtítulos quemados; firma sonora; portada con el gancho al centro</td></tr>
      <tr><td>Volanteo y WhatsApp</td><td>Volante tiro y retiro</td><td>A5</td><td>148 × 210 mm + 3 mm, PDF; PNG 1080 × 1528 px</td><td>QR ≥ 2,5 × 2,5 cm (AJI-QR)</td></tr>
      <tr><td>Puerta del local y almacén</td><td>Afiche</td><td>A3 y A4</td><td>297 × 420 mm y 210 × 297 mm + 3 mm, PDF</td><td>QR ≥ 8 cm en A3, ≥ 5 cm en A4</td></tr>
      <tr><td>Rodaje del reel</td><td>Etiqueta y ticket</td><td>10 × 15 cm · tira de 80 mm</td><td>PDF</td><td>Para imprimir y grabar en el almacén</td></tr>
    </tbody></table></div>
  <p class="note">Medidas de trabajo habituales de cada red.</p>

  <h3 class="sub-h">Comparativa A · B · C</h3>
  <div class="tw"><table class="tbl cmp">
    <thead><tr><th>Criterio</th><th>A · ¡Chamba YA!</th><th>B · Crece con AJI</th><th>C · Por talento</th></tr></thead>
    <tbody>
      <tr><td>Qué la hace única</td><td>Lenguaje del cartel de puerta</td><td>Metáfora de aprendizaje</td><td>Solo la puede firmar una importadora: usa su idioma (cajón, docena, unidad)</td></tr>
      <tr><td>Dato duro visible</td><td>Alto: hoja limpia abajo</td><td>Medio: tarjeta lateral</td><td>Alto: la etiqueta es la pieza</td></tr>
      <tr><td>Se entiende en 3 s</td><td>Sí</td><td>Sí, pero promete «crecer»</td><td>Sí: «Destino: TÚ»</td></tr>
      <tr><td>Riesgo</td><td>«YA» exige fecha real</td><td>Puede leerse como ascenso</td><td>El juego de palabras no debe comerse el dato</td></tr>
      <tr><td>Producción</td><td>Muy barata: cartulina y cinta</td><td>Media: cajas y planta</td><td>Media: caja, cinta impresa, sello y etiqueta</td></tr>
      <tr><td>Uso sugerido</td><td>Táctico: puerta y WhatsApp</td><td>Alternativa institucional</td><td><b>Campaña principal</b></td></tr>
    </tbody></table></div>
  <p class="decide"><b>Recomendación de Neko y Shiro: C como campaña principal y A como táctica.</b> La decisión es de Izumi y del cliente.</p>
</section>

<section id="logo" class="wrap block logo-sec" aria-labelledby="l-t">
  <svg class="lgbig" viewBox="0 -15 117 84" role="img" aria-label="Logo propuesta, dirección b, wordmark"><use href="#lg-word"/></svg>
  <div><h2 id="l-t">Logo propuesta</h2>
  <p>Las piezas usan la dirección b) <b>«Wordmark»</b> de la v2, marcada como «Logo propuesta». Va pequeña y en una esquina, así que <b>funciona igual con el logo actual</b>: se reemplaza en el mismo lugar y tamaño si el cliente no aprueba el refresco.</p></div>
</section>

<section class="wrap block pend" aria-labelledby="pe-t">
  <h2 id="pe-t">Regla de copy y frases por confirmar</h2>
  <div class="rule-grid">
    <div class="rule"><h3>Regla de copy (12/12)</h3>
      <dl class="rl">
        <dt>Sueldo</dt><dd>«Sueldo por encima del mercado». Sin monto.</dd>
        <dt>Horario</dt><dd>Solo «Lunes a sábado». Sin horas ni turnos.</dd>
        <dt>Todo lo demás</dt><dd>«Te damos todos los detalles en la entrevista»: monto, horario exacto, beneficios, distrito, vacantes y contrato.</dd>
        <dt>Contacto</dt><dd>WhatsApp 966 378 988 y QR real a wa.me/51966378988.</dd>
        <dt>Nunca</dt><dd>«Beneficios de ley», planilla, CTS, gratificación ni a los dueños en las piezas.</dd>
      </dl></div>
    <div class="rule"><h3>Frases opcionales <span class="pc">por confirmar</span></h3>
      <p>Pueden usarse solo cuando Izumi y el cliente las confirmen. Mientras tanto, llevan esta marca en los bocetos.</p>
      <ul class="pcl">
        <li>«No cobramos por postular»</li>
        <li>«Con EPP y capacitación en seguridad» <small>(carrusel, lámina 3)</small></li>
        <li>«¿Sabes chino? Suma. ¿No sabes? No es requisito» <small>(carrusel, lámina 4, y WhatsApp)</small></li>
        <li>«Domingos libres»</li>
      </ul></div>
  </div>
  <p class="note">Notas de producción: el usuario de Instagram de las maquetas es de ejemplo y los «Me gusta» van sin cifras. Las tipografías son de Google Fonts (licencia abierta). Las personas son ilustradas.</p>
</section>
</main>
<footer class="wrap foot">Sala Diseño y Visual · Shiro · Bocetos de dirección v4 · 12/12/2026. Las frases «por confirmar» se retiran o se confirman antes de publicar.</footer>
<script>{JS}</script>
</body>
</html>''')
    return "".join(H)

CSS = r"""
:root{color-scheme:light;--ink:#231F1C;--paper:#EFE8DC;--red:#D62828;--redd:#A81E1E;--kraft:#C99A62;--mut:#5B4F45}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.55 'IBM Plex Sans',Arial,sans-serif;overflow-x:hidden}
.defs{position:absolute}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px 12px;z-index:9}
.wrap{max-width:1240px;margin:0 auto;padding:0 24px}
svg.art{display:block;width:100%;height:auto}
.st{font-family:'Big Shoulders Stencil Display','Saira Stencil One',Impact,'Arial Narrow',sans-serif;font-weight:900}
.mono{font-family:'IBM Plex Mono',ui-monospace,Menlo,monospace}
.sans{font-family:'IBM Plex Sans',Arial,sans-serif}
.lbl{fill:#5B4F45;font-weight:600;letter-spacing:.06em}
.tape-t{font-family:Archivo,Arial,sans-serif;font-weight:800;letter-spacing:.04em}
.tape-a,.an{font-family:Anton,Impact,'Arial Narrow',sans-serif;letter-spacing:.02em}
.mk{font-family:'Permanent Marker','Comic Sans MS',cursive}
.nun{font-family:Nunito,Arial,sans-serif;font-weight:900}
h1,h2,h3{line-height:1.1;margin:0}
code{font-family:'IBM Plex Mono',monospace;font-size:.92em;background:rgba(35,31,28,.07);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}
.vl{display:inline-block;font:700 13px/1.3 'IBM Plex Mono',monospace;border:1.5px dashed currentColor;border-radius:5px;padding:0 6px;background:#fff;color:var(--ink);vertical-align:1px;white-space:nowrap}
.vl.dark{background:transparent;color:#fff}
.btn{display:inline-flex;align-items:center;gap:8px;font:700 15px/1 'IBM Plex Sans',sans-serif;border:2px solid var(--ink);background:var(--ink);color:#fff;border-radius:999px;padding:10px 16px;cursor:pointer;min-height:44px}
.btn svg{width:18px;height:18px;fill:currentColor;color:currentColor}
.btn.ghost{background:transparent;color:inherit;border-color:currentColor}
.btn:focus-visible,.car:focus-visible{outline:3px solid var(--red);outline-offset:3px}

/* portada */
.cover{background:#2B2724;color:#F4EDE2;padding:28px 0 26px;position:relative;overflow:hidden}
.cover:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.025) 0 2px,transparent 2px 9px)}
.cover-grid{position:relative;display:grid;grid-template-columns:minmax(0,330px) minmax(0,1fr);gap:28px;align-items:center}
.kick{font:600 14px/1.3 'IBM Plex Mono',monospace;letter-spacing:.04em;color:#F0B6AE;margin:0 0 12px;text-transform:uppercase}
.cover h1{font:900 clamp(40px,5.2vw,64px)/.95 'Big Shoulders Stencil Display','Saira Stencil One',Impact,sans-serif;letter-spacing:.01em;color:#fff}
.lead{font-size:17px;margin:14px 0 12px;color:#E9E1D5}
.meta{list-style:none;margin:0 0 16px;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.meta li{font:600 13px/1 'IBM Plex Mono',monospace;border:1px solid rgba(255,255,255,.3);border-radius:999px;padding:7px 10px}
.toc{display:flex;flex-wrap:wrap;gap:8px}
.toc a{color:#fff;font:700 14px/1 'IBM Plex Sans',sans-serif;text-decoration:none;background:var(--red);padding:9px 12px;border-radius:6px}
.toc a+a{background:rgba(255,255,255,.1)}
.hero{margin:0}.hero figcaption{font-size:14px;color:#D7CEC1;margin-top:8px}
.hero-d{border-radius:14px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.45)}
.hero-m{display:none;border-radius:12px;overflow:hidden}
.resumen{margin-top:26px}
.resumen ol{margin:0;padding:18px 22px 18px 42px;background:#fff;border-radius:12px;border-left:6px solid var(--red);box-shadow:0 2px 0 rgba(0,0,0,.05);display:grid;gap:6px}

/* conceptos */
.concept{padding:54px 0 40px}
.chead{max-width:760px;margin-bottom:26px}
.chead p{margin:8px 0 0;font-size:17px}
.ck{font:700 14px/1 'IBM Plex Mono',monospace!important;letter-spacing:.08em;text-transform:uppercase;color:var(--redd)}
.chead h2{font:900 clamp(38px,5vw,60px)/.95 'Big Shoulders Stencil Display',Impact,sans-serif;margin-top:6px}
.badge{display:inline-block;background:var(--red);color:#fff;font:700 13px/1 'IBM Plex Mono',monospace;padding:7px 10px;border-radius:4px;transform:rotate(-2deg);letter-spacing:.06em;text-transform:uppercase}
.badge.alt{background:#FFD23F;color:var(--ink)}.badge.alt2{background:#3B7A33}
.sub-h{font:900 30px/1 'Big Shoulders Stencil Display',Impact,sans-serif;margin:46px 0 6px}
.sz{font:500 14px/1.5 'IBM Plex Mono',monospace;color:var(--mut);margin:0 0 16px}
.duo{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:40px;align-items:start}
.notes h3{font:700 24px/1.15 'IBM Plex Sans',sans-serif;margin-bottom:6px}
.ticks{padding:0;margin:0 0 18px;list-style:none;display:grid;gap:10px}
.ticks li{padding-left:28px;position:relative}
.ticks li:before{content:"";position:absolute;left:0;top:6px;width:16px;height:12px;border:3px solid var(--red);border-width:0 0 3px 3px;transform:rotate(-45deg) scale(.8)}
.vbox{background:#fff;border:2px dashed var(--ink);border-radius:10px;padding:12px 16px;font-size:15px}
.vbox b{display:block}

/* celulares */
.phone{width:min(100%,380px);background:#141414;border-radius:46px;padding:10px;box-shadow:0 30px 60px -20px rgba(0,0,0,.55),inset 0 0 0 2px #3a3a3a;margin:0 auto}
.screen{background:#fff;border-radius:37px;overflow:hidden;position:relative;color:#111}
.s916{aspect-ratio:9/16}
.s916>svg.art{position:absolute;inset:0;width:100%;height:100%}
.sb{display:flex;justify-content:space-between;align-items:center;padding:12px 24px 6px;font:700 14px/1 'IBM Plex Sans',sans-serif}
.sbi{display:flex;gap:6px;align-items:center}.sbi svg{height:12px;width:auto;fill:currentColor;color:currentColor}.sbi .bt{height:13px}
.ic{width:24px;height:24px;color:#111;flex:none}
.ig-bar{display:flex;align-items:center;gap:10px;padding:6px 12px;font-size:16px}.ig-bar b{flex:1;text-align:center;margin-right:24px}
.ig-head{display:flex;align-items:center;gap:10px;padding:8px 12px}.ig-head div{flex:1;line-height:1.2}.ig-head b{display:block;font-size:14px}.ig-head small{font-size:13px;color:#555}
.av{width:34px;height:34px;border-radius:50%;flex:none;box-shadow:0 0 0 2px #fff,0 0 0 4px var(--red)}
.ig-act{display:flex;gap:14px;padding:10px 12px 4px}.ig-act .sp{flex:1}.liked .ic{color:#E0245E}
.ig-cap{padding:0 12px 10px;font-size:14px;line-height:1.4}.ig-cap p{margin:4px 0}.likes{font-weight:700}.more{color:#666}
.ig-nav{display:flex;justify-content:space-around;padding:10px 0 14px;border-top:1px solid #eee}
.st-top{position:absolute;left:0;right:0;top:0;padding:10px 10px 0;background:linear-gradient(rgba(0,0,0,.45),transparent);color:#fff}
.segs{display:flex;gap:4px}.segs i{flex:1;height:3px;border-radius:2px;background:rgba(255,255,255,.4)}.segs i.on,.segs i.cur{background:#fff}
.st-user{display:flex;align-items:center;gap:8px;margin-top:8px;font-size:13px}.st-user .av{width:28px;height:28px}.st-user small{opacity:.85;font-size:13px}.st-user .sp{flex:1}.st-user .ic,.st-bot .ic{color:#fff}
.st-bot{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:12px;padding:12px;background:linear-gradient(transparent,rgba(0,0,0,.5))}
.reply{flex:1;border:1.5px solid rgba(255,255,255,.8);color:#fff;border-radius:999px;padding:8px 14px;font-size:14px}
.pfig{margin:0}.pfig figcaption{text-align:center;font:600 14px/1.3 'IBM Plex Mono',monospace;margin-top:10px}
.stories{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}

/* carrusel */
.car-wrap{position:relative}
.car{list-style:none;margin:0;padding:6px 2px 18px;display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;scrollbar-width:thin}
.slide{flex:0 0 min(380px,calc(100% - 24px));scroll-snap-align:start}
.sl-in{border-radius:8px;overflow:hidden;box-shadow:0 14px 30px -12px rgba(0,0,0,.5)}
.slide p{margin:8px 0 0;font:600 14px/1.3 'IBM Plex Mono',monospace}
.car-ctrl{display:flex;gap:8px;justify-content:flex-end}.car-ctrl .btn{padding:8px 12px}.car-ctrl .btn svg{width:22px;height:22px}.flip svg{transform:scaleX(-1)}

/* reel */
.reel-band{background:#1C1A18;color:#F2EBE0;padding:10px 0 46px;margin-top:46px}
.reel-band .sz{color:#CFC5B7}
.reel{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:40px;align-items:start}
.scenes{position:absolute;inset:0}
.scene{position:absolute;inset:0;margin:0;opacity:0}
.scene svg.art{width:100%;height:100%}
.scene figcaption{display:none}
.sub{position:absolute;left:8%;right:18%;top:74%;margin:0;text-align:center;font:600 15px/1.35 'IBM Plex Sans',sans-serif;color:#fff;background:rgba(0,0,0,.74);border-radius:8px;padding:6px 10px}
.rl-ui{position:absolute;inset:0;color:#fff;pointer-events:none}
.rl-t{position:absolute;left:16px;top:16px;font:700 18px/1 'IBM Plex Sans',sans-serif;text-shadow:0 1px 4px rgba(0,0,0,.6)}
.rl-side{position:absolute;right:10px;bottom:120px;display:grid;gap:18px}.rl-side .ic{color:#fff;filter:drop-shadow(0 1px 3px rgba(0,0,0,.6))}
.rl-user{position:absolute;left:12px;bottom:52px;display:flex;align-items:center;gap:8px;font-size:14px;text-shadow:0 1px 4px rgba(0,0,0,.7)}.rl-user .av{width:28px;height:28px}
.rl-audio{position:absolute;left:12px;right:56px;bottom:22px;font-size:13px;display:flex;gap:6px;align-items:center;text-shadow:0 1px 4px rgba(0,0,0,.7);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.rl-audio svg{width:15px;height:15px;fill:currentColor;flex:none}
.prog{position:absolute;left:0;right:0;bottom:0;height:5px;background:rgba(255,255,255,.3)}
.prog i{display:block;height:100%;background:var(--red);transform-origin:left;animation:prog 30s linear infinite}
.ctrl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;margin-top:16px}
.reel-band .btn{background:#F2EBE0;color:#1C1A18;border-color:#F2EBE0}.reel-band .btn.ghost{background:transparent;color:#F2EBE0}
.tc{font:600 15px/1 'IBM Plex Mono',monospace;min-width:110px;text-align:center}
.reel.paused *,.reel.paused *:before{animation-play-state:paused!important}
.guion{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.guion li{display:grid;grid-template-columns:76px minmax(0,1fr);gap:2px 12px;padding:10px 14px;border-radius:10px;background:rgba(255,255,255,.05);border-left:4px solid transparent;transition:background .2s}
.guion li b{font:700 14px/1.3 'IBM Plex Mono',monospace;color:#F0B6AE;grid-row:span 2}
.guion li span{font:900 22px/1.05 'Big Shoulders Stencil Display',Impact,sans-serif;letter-spacing:.02em}
.guion li em{font-style:normal;font-size:14px;color:#CFC5B7}
.guion li.on{background:rgba(214,40,40,.22);border-left-color:var(--red)}
.reel.static{grid-template-columns:1fr}
.reel.static .guion{display:none}
.reel.static .phone{width:100%;background:none;box-shadow:none;padding:0;border-radius:0}
.reel.static .screen{aspect-ratio:auto;background:none;border-radius:0;overflow:visible}
.reel.static .scenes{position:static;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.reel.static .scene{position:relative;opacity:1!important;animation:none!important}
.reel.static .scene svg.art{height:auto;border-radius:12px}
.reel.static .scene *{animation:none!important}
.reel.static .sub,.reel.static .rl-ui,.reel.static .prog,.reel.static #rp,.reel.static .tc{display:none}
.reel.static .scene figcaption{display:block;font-size:14px;margin-top:6px;color:#E9E1D5}.reel.static .scene figcaption b{font-family:'IBM Plex Mono',monospace;color:#F0B6AE;margin-right:6px}
@media (prefers-reduced-motion:reduce){.prog i,.reel .scene,.reel .anim{animation:none!important}}

/* whatsapp */
.wa .screen{background:#EFEAE2}
.wa-bar{display:flex;align-items:center;gap:10px;background:#0B6B57;color:#fff;padding:8px 12px}.wa-bar .ic{color:#fff}.wa-bar b{display:block;font-size:15px}.wa-bar small{font-size:13px;opacity:.9}.wa-bar .av{box-shadow:none}
.wa .sb{background:#0B6B57;color:#fff}
.wa-body{padding:12px 10px;min-height:520px;background-color:#EFEAE2;background-image:radial-gradient(rgba(0,0,0,.05) 1.5px,transparent 1.6px);background-size:18px 18px}
.bub{max-width:88%;border-radius:10px;padding:6px 8px 4px;font-size:14px;line-height:1.38;box-shadow:0 1px 1px rgba(0,0,0,.12);margin-bottom:8px;position:relative}
.bub p{margin:4px 2px}
.bub time{display:flex;justify-content:flex-end;gap:4px;align-items:center;font-size:13px;color:#555}.bub time svg{width:18px;height:11px;color:#2C8FD6}
.bub.in{background:#fff;border-top-left-radius:0}.bub.out{background:#D9FDD3;margin-left:auto;border-top-right-radius:0;max-width:60%}
.bimg{border-radius:6px;overflow:hidden;max-height:220px}
.wa-note{font-size:13px;text-align:center;background:#FFF4CC;border-radius:8px;padding:5px 8px;margin:6px 10px;color:#3A3530}
.wa-in{display:flex;align-items:center;gap:10px;padding:8px 10px 14px;background:#EFEAE2}.wa-in>span:first-child{flex:1;background:#fff;border-radius:999px;padding:10px 14px;color:#666;font-size:14px}
.mic{width:42px;height:42px;border-radius:50%;background:#0B6B57;display:grid;place-items:center}.mic .ic{color:#fff}
.wa-duo{grid-template-columns:minmax(0,380px) minmax(0,1fr)}
.wall{position:relative;border-radius:14px;padding:44px 26px 40px;display:grid;grid-template-columns:1fr 1fr;gap:28px;overflow:hidden;
  background:repeating-linear-gradient(180deg,#A9AFB5 0 10px,#D3D7DB 10px 22px,#8B9198 22px 30px,#7A8087 30px 34px);box-shadow:inset 0 0 80px rgba(0,0,0,.45)}
.wall:after{content:"";position:absolute;left:0;right:0;bottom:0;height:22px;background:#4B4F55}
.sheet{margin:0;position:relative;box-shadow:0 18px 26px -10px rgba(0,0,0,.6);background:#fff;z-index:1}
.sheet.s1{transform:rotate(-2deg)}.sheet.s2{transform:rotate(1.6deg);margin-top:20px}
.sheet:before,.sheet:after{content:"";position:absolute;top:-14px;width:96px;height:30px;background:rgba(244,241,232,.6);box-shadow:0 1px 2px rgba(0,0,0,.12);z-index:2;clip-path:polygon(4% 0,96% 0,100% 20%,96% 40%,100% 60%,96% 80%,100% 100%,4% 100%,0 80%,4% 60%,0 40%,4% 20%,0 0)}
.sheet:before{left:-22px;transform:rotate(-34deg)}.sheet:after{right:-22px;transform:rotate(32deg)}
.sheet figcaption{position:absolute;left:8px;bottom:-30px;font:700 14px/1 'IBM Plex Mono',monospace;color:#fff;background:var(--ink);padding:5px 8px;border-radius:4px}

/* A y B */
.cA{background:linear-gradient(160deg,#FFE58A 0%,#FFD23F 55%,#F5C52B 100%);position:relative;overflow:hidden}
.cA:before{content:"";position:absolute;inset:-20%;background:repeating-linear-gradient(-27deg,transparent 0 120px,rgba(214,40,40,.09) 120px 150px)}
.cA .wrap{position:relative}
.art-card{margin:0}.art-card svg.art{border-radius:6px;box-shadow:0 22px 40px -16px rgba(0,0,0,.55)}
.art-card figcaption{font-size:14px;margin-top:10px}.art-card figcaption b{display:block;font:700 14px/1.3 'IBM Plex Mono',monospace}
.a-grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:start}
.a1{transform:rotate(-2deg)}.a2{transform:rotate(2deg);margin-top:90px}.a3{transform:rotate(-1.5deg);margin-top:180px}
.cA .vbox{margin-top:34px;max-width:640px}
.cB{background:#FBF5EC;border-top:1px solid #E6D9C4}
.b-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.5fr);gap:28px;align-items:end}
.b1{margin-bottom:0}.b2{margin-bottom:110px}.b3{margin-bottom:220px}
.cB .vbox{max-width:640px;margin-top:34px}

/* bloques */
.block{padding:50px 24px 10px}
.block h2{font:900 40px/1 'Big Shoulders Stencil Display',Impact,sans-serif;margin-bottom:12px}
.block>p{max-width:820px}
.people{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin-top:20px}
.pcard{margin:0;background:linear-gradient(#E3DACB 0 76%,#6E675C 76%);border-radius:12px;padding:14px 10px 12px;position:relative;overflow:hidden}
.pcard:after{content:"";position:absolute;left:0;right:0;top:76%;height:8px;background:repeating-linear-gradient(90deg,#F2C230 0 18px,#231F1C 18px 36px)}
.pcard svg{display:block;height:230px;width:100%}
.pcard figcaption{background:#fff;border-radius:8px;padding:10px;font-size:13.5px;line-height:1.4;margin-top:16px;position:relative;z-index:1}.pcard figcaption b{display:block;font-size:15px}
.qr-sec{display:grid;grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center}
.qrbig{width:200px;height:200px;border:10px solid #fff;border-radius:8px;box-shadow:0 8px 20px -8px rgba(0,0,0,.4)}
.fichas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ficha{background:#fff;border-radius:12px;padding:18px;min-width:0}
.ficha h3{font:700 19px/1.2 'IBM Plex Sans',sans-serif;margin-bottom:12px}
.pal{list-style:none;padding:0;margin:0 0 12px;display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:8px}
.pal li{font-size:13px;line-height:1.25}.pal span{display:block;height:44px;border-radius:6px;border:1px solid rgba(0,0,0,.12);margin-bottom:4px}.pal b{display:block}.pal code{font-size:13px;padding:0;background:none}
.ct{width:100%;border-collapse:collapse;font-size:13px;line-height:1.3}
.ct th{text-align:left;font-weight:700;border-bottom:2px solid var(--ink);padding:4px}.ct td{border-bottom:1px solid #E5DED2;padding:6px 4px;vertical-align:top}
.ct th:nth-child(5),.ct td:nth-child(5){display:none}
.ct code{font-size:13px;padding:0;background:none}
.sw{display:inline-grid;place-items:center;width:40px;height:30px;border-radius:5px;border:1px solid rgba(0,0,0,.12)}.sw b{font:700 15px/1 'IBM Plex Sans',sans-serif}
.num{font-family:'IBM Plex Mono',monospace;font-weight:700;white-space:nowrap}.num.ok{color:#1E6B2E}.num.mid{color:#8A5A00}.num.no{color:#A81E1E}
.ficha dl{margin:14px 0 0;font-size:14px}.ficha dt{font-weight:700;margin-top:8px}.ficha dd{margin:2px 0 0}
.f-st{font-family:'Big Shoulders Stencil Display',Impact,sans-serif;font-weight:900;font-size:17px}.f-mono{font-family:'IBM Plex Mono',monospace}.f-sans{font-family:'IBM Plex Sans',sans-serif;font-weight:700}
.f-an{font-family:Anton,Impact,sans-serif;font-size:16px}.f-mk{font-family:'Permanent Marker',cursive}.f-nun{font-family:Nunito,sans-serif;font-weight:900}
.tw{overflow-x:auto;max-width:100%}
.tbl{width:100%;border-collapse:collapse;background:#fff;border-radius:10px;overflow:hidden;font-size:14.5px}
.tbl th{background:var(--ink);color:#fff;text-align:left;padding:10px 12px;font-weight:700}.tbl td{padding:10px 12px;border-bottom:1px solid #E5DED2;vertical-align:top}
.cmp td:last-child{background:#FFF1EF}
.note{font-size:14px;color:var(--mut)}
.decide{background:var(--red);color:#fff;border-radius:10px;padding:14px 18px;font-size:16px}
.logo-sec{display:grid;grid-template-columns:200px minmax(0,1fr);gap:28px;align-items:center}
.lgbig{width:200px;background:#fff;padding:18px;border-radius:12px}
.pend ul{padding-left:20px;display:grid;gap:6px}
.foot{padding:30px 24px 40px;font-size:14px;color:var(--mut)}

/* ---- v4: más aire y jerarquía; marca discreta «por confirmar» ---- */
body{line-height:1.6}
.resumen{margin-top:40px}
.resumen ol{padding:24px 28px 24px 48px;gap:12px;font-size:17px}
.concept{padding:76px 0 60px}
.chead{margin-bottom:36px}
.sub-h{margin:64px 0 10px}
.ticks{gap:14px}
.block{padding:68px 24px 16px}
.pc{display:inline-block;font:600 13.5px/1.4 'IBM Plex Sans',Arial,sans-serif;color:#6B5F55;background:#F3EEE6;border:1px dotted #9C8F84;border-radius:999px;padding:0 9px;vertical-align:2px;white-space:nowrap;letter-spacing:.01em}
.okbox{background:#F1F6EE;border-left:5px solid #2E7D27;border-radius:10px;padding:14px 18px;font-size:15px;color:#22311F}
.okbox b{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#2E7D27;margin-bottom:2px}
.note-q{margin-top:34px;max-width:680px;font-size:15px;color:var(--mut);border-left:3px solid #CFC4B6;padding:4px 0 4px 14px}
.rule-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:28px;margin-top:8px}
.rule{background:#fff;border-radius:14px;padding:24px 26px;box-shadow:0 2px 0 rgba(0,0,0,.05)}
.rule h3{font:700 20px/1.2 'IBM Plex Sans',sans-serif;margin-bottom:14px}
.rl{display:grid;grid-template-columns:max-content 1fr;gap:10px 18px;margin:0}
.rl dt{font:700 13px/1.7 'IBM Plex Mono',monospace;text-transform:uppercase;letter-spacing:.05em;color:var(--red)}
.rl dd{margin:0}
.pcl{margin:12px 0 0;padding-left:20px;display:grid;gap:8px}
.pcl small{color:var(--mut)}
@media (max-width:960px){.rule-grid{grid-template-columns:1fr}}

@media (max-width:1100px){
  .people{grid-template-columns:repeat(3,minmax(0,1fr))}
  .fichas{grid-template-columns:1fr}
  .ct th:nth-child(5),.ct td:nth-child(5){display:table-cell}
}
@media (max-width:960px){
  .cover-grid{grid-template-columns:1fr}
  .duo,.reel,.wa-duo{grid-template-columns:1fr}
  .stories{grid-template-columns:1fr}
  .a-grid,.b-grid{grid-template-columns:1fr;max-width:520px;margin:0 auto}
  .a1,.a2,.a3{transform:none;margin-top:0}.b1,.b2,.b3{margin-bottom:0}
  .b-grid .b3{order:-1}
  .cB .vbox{margin-top:30px}
}
@media (max-width:719px){
  .wrap{padding:0 14px}.block{padding:40px 14px 8px}
  .hero-d{display:none}.hero-m{display:block}
  .wall{grid-template-columns:1fr;padding:34px 16px 44px;gap:44px}
  .people{grid-template-columns:repeat(2,minmax(0,1fr))}
  .qr-sec,.logo-sec{grid-template-columns:1fr}
  .ct th:nth-child(5),.ct td:nth-child(5){display:none}
  .sub-h{font-size:28px}
  .guion li{grid-template-columns:64px minmax(0,1fr)}
}
@media (max-width:440px){.pcard svg{height:190px}.pcard{padding:10px 6px}}
"""

JS = r"""
(function(){
  var reel=document.getElementById('reel'); if(!reel) return;
  var rp=document.getElementById('rp'), rs=document.getElementById('rs'), tc=document.getElementById('tc');
  var bar=reel.querySelector('.prog i'), rows=[].slice.call(document.querySelectorAll('#guion li'));
  var cuts=[0,3,6,9,15,21,25,30];
  var mq=window.matchMedia('(prefers-reduced-motion: reduce)');
  function setStatic(on){reel.classList.toggle('static',on);rs.setAttribute('aria-pressed',on?'true':'false');rs.querySelector('span').textContent=on?'Ver animación':'Ver como tira';}
  if(mq.matches) setStatic(true);
  rp.addEventListener('click',function(){var p=reel.classList.toggle('paused');rp.setAttribute('aria-pressed',p?'true':'false');
    rp.querySelector('span').textContent=p?'Reproducir':'Pausar';rp.querySelector('use').setAttribute('href',p?'#i-play':'#i-pause');});
  rs.addEventListener('click',function(){setStatic(!reel.classList.contains('static'));});
  function tick(){
    var a=bar.getAnimations?bar.getAnimations()[0]:null;
    if(a&&a.currentTime!=null&&!reel.classList.contains('static')){
      var t=(a.currentTime/1000)%30, i=0; while(i<6&&t>=cuts[i+1]) i++;
      tc.textContent='0:'+String(Math.floor(t)).padStart(2,'0')+' / 0:30';
      rows.forEach(function(r,k){r.classList.toggle('on',k===i);});
    }
  }
  setInterval(tick,250); tick();
  var car=document.getElementById('car');
  [].forEach.call(document.querySelectorAll('.car-ctrl .btn'),function(b){b.addEventListener('click',function(){
    var s=car.querySelector('.slide'); car.scrollBy({left:(s.offsetWidth+18)*Number(b.dataset.dir),behavior:mq.matches?'auto':'smooth'});});});
})();
"""

if __name__ == "__main__":
    html = page()
    open(OUT, "w", encoding="utf-8").write(html)
    print("bytes", len(html.encode()))
