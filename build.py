# Arma index.html (la página de links de Lemora). Se corre: python build.py
WHATSAPP = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
# Borde de botones y redes: '0' = sin borde (como la web). Para volver al borde blanco: '3px solid #fff'
BORDE = '0'
FLECHA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def boton(href, titulo, sub, clase='', extra='', icono=FLECHA):
    return (f'<a class="boton {clase}" href="{href}" rel="noopener" {extra}>'
            f'<span class="t"><b>{titulo}</b>{("<small>"+sub+"</small>") if sub else ""}</span><span class="f {'wa' if icono is WHATSAPP else ''}">{icono}</span></a>')

BOTONES = '\n  '.join([
    boton('https://wa.me/5491177414762?text=Hola,%20quiero%20probar%20el%20plan%20B%C3%A1sico', 'Probar gratis Básico', 'Un mes gratis, sin tarjeta', '', '', WHATSAPP),
    boton('https://tiendaslemora.com/', 'Web de Lemora', ''),
    boton('https://tiendaslemora.com/basico/', 'Plan Básico', '$12.490 al mes'),
    boton('https://tiendaslemora.com/premium/', 'Plan Premium', '$18.990 al mes'),
    boton('https://tiendaslemora.com/#tiendas', 'Tiendas de ejemplo', ''),
    boton('https://chat.whatsapp.com/EkqvWq54NmtIfLoa8AlTU9', 'Club de Emprendedores', 'Comunidad con recursos', '', '', WHATSAPP),
    '<!-- OCULTO hasta confirmar el dia: master class -->',
    boton('https://lemora-masterclass.vercel.app', 'Master class: tu tienda para las fiestas', 'Entrá al grupo de WhatsApp.', '', 'hidden'),
])



HTML = r'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Lemora. Tu tienda online. Sin comisiones.</title>
<meta name="theme-color" content="#7fa9e6">
<meta name="description" content="Probá Lemora gratis 1 mes, sin tarjeta. Tu tienda online sin comisiones.">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="48x48" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/Manrope.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:locale" content="es_LA">
<meta property="og:site_name" content="Lemora">
<meta property="og:url" content="https://lemora-links.vercel.app/">
<meta property="og:title" content="Lemora. Tu tienda online. Sin comisiones.">
<meta property="og:description" content="Probá Lemora gratis 1 mes, sin tarjeta.">
<meta property="og:image" content="https://lemora-links.vercel.app/img/og-lemora.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Lemora: tu tienda online, sin comisiones, con los pedidos directo en WhatsApp">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://lemora-links.vercel.app/img/og-lemora.jpg">
<style>
@font-face{font-family:Manrope;src:url(fonts/Manrope.woff2) format("woff2");font-weight:200 800;font-style:normal;font-display:swap}
:root{--violeta:#664fd3;--violeta-osc:#4a35b0;--lila:#E2D9FF;--lavanda:#B9ABF0;--crema:#FFF3C6;--naranja:#FF9A52;--noche:#17122F}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
a,button{touch-action:manipulation}
html{background:#7fa9e6;overflow-x:hidden}
body{font-family:Manrope,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#fff;min-height:100vh;min-height:100svh;overflow-x:hidden;-webkit-text-size-adjust:100%;text-size-adjust:100%}
.cielo{position:fixed;inset:-6% -6%;z-index:-1;background:#7fa9e6 url(img/cielo.jpg) center bottom/cover no-repeat;transform:translate3d(var(--cx,0px),var(--cy,0px),0);transition:transform .5s cubic-bezier(.16,1,.3,1)}
/* velo blanco sobre el cielo (plano, sin degradado) */
.cielo::after{content:"";position:absolute;inset:0;background:rgba(255,255,255,.1)}
.pagina{position:relative;max-width:460px;min-height:100vh;min-height:100svh;margin:0 auto;display:flex;flex-direction:column;justify-content:center;padding:max(16px,env(safe-area-inset-top)) 20px max(60px,calc(env(safe-area-inset-bottom) + 36px))}
/* logo acolchado (imagen de marca/assets/logo-acolchado.png) */
.logo{position:relative;z-index:3;margin:6px auto 0;width:88%;animation:flotarlogo 6s ease-in-out infinite;filter:drop-shadow(0 20px 18px rgba(30,40,120,.38))}
.logo img{display:block;width:100%;height:auto}
@keyframes flotarlogo{0%,100%{transform:translateY(0) rotate(-1deg)}50%{transform:translateY(-9px) rotate(1deg)}}
.brillo{position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen;opacity:0;animation:pasar 7s ease-in-out infinite 1.5s;
 background:linear-gradient(105deg,transparent 40%,rgba(255,255,255,.7) 50%,transparent 60%);background-size:260% 100%;
 -webkit-mask:url(img/logo-acolchado.webp) center/100% 100% no-repeat;mask:url(img/logo-acolchado.webp) center/100% 100% no-repeat}
@keyframes pasar{0%{opacity:0;background-position:130% 0}12%{opacity:.9}40%{opacity:0;background-position:-40% 0}100%{opacity:0;background-position:-40% 0}}
.lema{position:relative;z-index:3;text-align:center;margin:0 0 34px;font-weight:600;width:81%;margin-left:auto;margin-right:auto;font-size:clamp(14px,4.65vw,20px);white-space:nowrap;letter-spacing:-.015em;line-height:1.2;color:var(--noche);text-shadow:0 0 14px rgba(255,255,255,.85),0 0 28px rgba(255,255,255,.6)}
.lema b{color:var(--violeta-osc);font-weight:700;margin-left:.25em}
/* botones: pildora inflada violeta con borde blanco */
.botones{position:relative;z-index:3;display:flex;flex-direction:column;gap:12px;width:81%;margin:0 auto}
.boton{position:relative;display:flex;align-items:center;gap:10px;min-height:62px;padding:8px 12px 8px 20px;border-radius:999px;text-decoration:none;color:#fff;
 border:__BORDE__;background:var(--noche);box-shadow:0 10px 18px rgba(14,10,50,.4),inset 0 4px 5px rgba(255,255,255,.22),inset 0 -8px 12px rgba(0,0,0,.5);
 transition:transform .22s cubic-bezier(.16,1,.3,1);animation:entrar .7s cubic-bezier(.16,1,.3,1) both}
.boton:active{transform:scale(.97)}
@media(hover:hover){.boton:hover{transform:translateY(-3px)}}
.boton .t{flex:1;line-height:1.2}
.boton .t b{display:block;font-size:18px;font-weight:600;letter-spacing:-.01em}
.boton .t small{display:block;margin-top:3px;font-size:13px;font-weight:500;color:#DFD8F8}
.boton .f{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--lila);color:var(--violeta);box-shadow:0 3px 6px rgba(0,0,0,.35),inset 0 2px 3px rgba(255,255,255,.9),inset 0 -4px 6px rgba(108,79,212,.4)}
.boton .f svg{width:20px;height:20px}
.boton .f.wa svg{width:19px;height:19px;transform:translate(.5px,-.5px)}
.botones .boton .f.wa{background:#25D366;color:#fff;box-shadow:0 3px 6px rgba(0,0,0,.3),inset 0 2px 3px rgba(255,255,255,.5),inset 0 -4px 6px rgba(0,100,40,.4)}
/* primer boton lila sobre el azul */
.botones .boton:nth-of-type(1){background:var(--lila);color:var(--noche);box-shadow:0 10px 18px rgba(14,10,50,.4),inset 0 4px 5px #fff,inset 0 -8px 12px rgba(108,79,212,.35)}
.botones .boton:nth-of-type(1) .t small{color:#4f4a5e}
.boton[hidden]{display:none}
.boton:focus-visible,.redes a:focus-visible{outline:3px solid var(--noche);outline-offset:4px}
/* agrupar por funcion sin cambiar tamanos: probar solo arriba, informacion en el medio, comunidad aparte */
.botones .boton:nth-of-type(1){margin-bottom:10px}.botones .boton:nth-of-type(6){margin-top:10px}
::selection{background:var(--violeta);color:#fff}
@keyframes entrar{0%{opacity:0;transform:translateY(46px) scale(.88)}60%{opacity:1;transform:translateY(-6px) scale(1.02)}100%{opacity:1;transform:none}}
.botones .boton:nth-of-type(1){animation-delay:.15s}.botones .boton:nth-of-type(2){animation-delay:.28s}.botones .boton:nth-of-type(3){animation-delay:.4s}
.botones .boton:nth-of-type(4){animation-delay:.52s}.botones .boton:nth-of-type(5){animation-delay:.64s}.botones .boton:nth-of-type(6){animation-delay:.76s}
/* pie */
.fila{position:relative;z-index:3;display:flex;align-items:flex-end;justify-content:space-between;width:81%;margin:12px auto 0;padding:0}
.redes{display:flex;gap:14px;padding-bottom:14px}
.redes a{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;color:#fff;text-decoration:none;border:__BORDE__;background:var(--violeta);box-shadow:0 10px 18px rgba(24,44,130,.3),inset 0 3px 4px rgba(255,255,255,.4),inset 0 -6px 9px rgba(40,20,140,.38);transition:transform .22s cubic-bezier(.16,1,.3,1)}
.redes a:hover{transform:translateY(-3px) scale(1.06)}.redes svg{width:22px;height:22px}
.morabob{position:relative;z-index:4;width:132px;margin:0 -4px -22px 0;pointer-events:none;animation:morabob 4.5s ease-in-out infinite;transform-origin:50% 100%}
.mora{display:block;width:100%;height:auto;filter:drop-shadow(0 14px 12px rgba(30,40,120,.4));transform-origin:50% 100%;transform:rotate(var(--giro,0deg)) translateY(var(--salto,0px)) scale(var(--esc,1));transition:transform .45s cubic-bezier(.34,1.56,.64,1)}
@keyframes morabob{0%,100%{transform:rotate(-3deg) translateY(0)}50%{transform:rotate(3deg) translateY(-8px)}}
@media(max-height:860px){.pagina{padding-top:12px;padding-bottom:56px}.logo{width:76%;margin-top:0}.lema{margin-top:0;margin-bottom:26px}.botones{gap:10px}.boton{min-height:56px}.boton .t b{font-size:17px}.boton .f{width:36px;height:36px}.fila{margin-top:10px}.morabob{width:112px}.redes{padding-bottom:10px}}
@media(max-height:700px){.pagina{padding-top:10px;padding-bottom:50px}.logo{width:66%;margin-top:0}.lema{margin-top:0;margin-bottom:20px}.botones{gap:8px}.botones .boton:nth-of-type(1){margin-bottom:4px}.botones .boton:nth-of-type(6){margin-top:4px}.boton{min-height:52px;padding:6px 10px 6px 22px}.boton .t b{font-size:16px}.boton .t small{margin-top:1px;font-size:12px}.boton .f{width:34px;height:34px}.fila{margin-top:6px}.redes a{width:50px;height:50px}.redes{padding-bottom:8px}.morabob{width:100px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.boton{opacity:1!important}}
</style>
</head>
<body>
<div class="cielo" aria-hidden="true"></div>

<main class="pagina" id="pagina">

 <div class="logo" role="img" aria-label="Lemora"><img src="img/logo-acolchado.webp" alt="" draggable="false" width="1000" height="333" fetchpriority="high"><div class="brillo"></div></div>

 <p class="lema">Tu tienda online. <b>Sin comisiones.</b></p>

 <nav class="botones" aria-label="Links de Lemora">
  __BOTONES__
 </nav>

 <div class="fila">
 <div class="redes">
  <a href="https://www.instagram.com/lemora.lat" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor"/></svg></a>
  <a href="https://www.tiktok.com/@lemora.lat" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 2h-3.2v13.1a2.9 2.9 0 1 1-2-2.8V9a6.2 6.2 0 1 0 5.2 6.1V8.5a7.4 7.4 0 0 0 4.3 1.4V6.7A4.3 4.3 0 0 1 16.6 2z"/></svg></a>
 </div>
 <div class="morabob"><img class="mora" id="mora" src="img/mora.webp" alt="" width="480" height="452" loading="lazy" decoding="async"></div>
 </div>
</main>

<script>
(function(){
 var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches; if(reduce)return;
 var root=document.documentElement, mora=document.getElementById('mora');
 // cielo: se desplaza un poco con el dedo/mouse o el scroll (mas lento que los botones)
 function cielo(nx,ny){root.style.setProperty('--cx',(nx*-18).toFixed(1)+'px');root.style.setProperty('--cy',(ny*-14).toFixed(1)+'px')}
 addEventListener('pointermove',function(e){cielo(e.clientX/innerWidth-.5,e.clientY/innerHeight-.5)},{passive:true});
 addEventListener('scroll',function(){cielo(0,Math.min(.5,scrollY/innerHeight))},{passive:true});
 // la Mora gira hacia el boton que tocas y da un saltito
 function mira(el){
  if(!mora)return; var m=mora.getBoundingClientRect(), b=el.getBoundingClientRect();
  var dx=(b.left+b.width/2)-(m.left+m.width/2), dy=(b.top+b.height/2)-(m.top+m.height/2);
  var giro=Math.max(-14,Math.min(14,dx/18))-6, arriba=dy<0;
  mora.style.setProperty('--giro',giro.toFixed(1)+'deg');
  mora.style.setProperty('--salto',(arriba?-12:-4)+'px'); mora.style.setProperty('--esc','1.06');
 }
 function suelta(){if(!mora)return;mora.style.setProperty('--giro','0deg');mora.style.setProperty('--salto','0px');mora.style.setProperty('--esc','1')}
 document.querySelectorAll('.boton').forEach(function(a){
  a.addEventListener('pointerenter',function(){mira(a)});a.addEventListener('pointerdown',function(){mira(a)});
  a.addEventListener('pointerleave',suelta);a.addEventListener('pointerup',function(){setTimeout(suelta,250)});a.addEventListener('pointercancel',suelta);
 });
})();
</script>
</body>
</html>
'''
open('index.html', 'w', encoding='utf8').write(HTML.replace('__BOTONES__', BOTONES).replace('__BORDE__', BORDE))
print('ok')
