# Misión Diciembre: dónde vamos

Juego calendario de adviento para Jorge ("BABYUWU <3"), hecho por Rosa. Un solo archivo: `index.html`.

## Cómo volver a abrirlo
1. Abre PowerShell y escribe:
   ```
   cd C:\Users\rosaf\calendario_babyuwu
   python -m http.server 8765
   ```
2. En el navegador: http://babyuwu.localhost:8765/ (recarga con Ctrl + F5).
3. Para seguir con Claude, abre otro PowerShell, escribe `claude` y dile:
   **"sigamos con el calendario de babyuwu, lee C:\Users\rosaf\calendario_babyuwu\ESTADO.md"**

Copia privada en línea: https://claude.ai/artifact/SeVw6Q7GVWGrviNAvYQJJh
GitHub (PÚBLICO desde el 2026-12-05, Rosa lo pidió): https://github.com/rosafdahc/mision-diciembre
Link para Jorge (GitHub Pages): https://rosafdahc.github.io/mision-diciembre/ — subir SIEMPRE con `sh herramientas/publicar.sh "mensaje"`: cambia `VERSION` y hace commit + push; la página compara su VERSION con la de GitHub y se recarga sola si hay una más nueva (evita la caché de 10 min).
Las fotos (fotos/) ya se suben. Solo se pueden abrir los días que ya existen en DAYS (función `listo`); los demás suenan a error.

## Qué ya está hecho
- **Portada:** playa de Puerto Colombia con "Brooklyn in the Summer", que arranca en el segundo 73,6 de su archivo, justo antes de "You feel like Brooklyn in the summer". Cualquier tecla entra al juego y apaga la canción. El botón ♪ está desde la portada.
- **Intro:** His Theme y un mensaje de Rosita al azar, sin repetir (8 mensajes).
- **Malecón (lobby):**
  - lluvia, nubes que se mueven, rueda que gira y agua con reflejo;
  - los muñequitos vuelan buscándose y se besan en "Legendary Lovers", con fuegos artificiales;
  - Babyuwu cambia de pose con un "pum";
  - estrella, rango, moneda y teclas del piano tienen sonido y movimiento;
  - botón SALIR rojo, JUGAR verde.
- **Mouse:** corazón pixel art.
- **Mensajes:** suenan al pasarlos.
- **Día 1 completo:** spike, Ronda 1 estrellas, tienda, Ronda 2 constelaciones, Jefe lluvia de meteoros y recompensa.
  - Dificultad subida dos veces.
  - Se acelera a medida que avanza.
- **Minijuego de baile:**
  - SOLO BABYUWU: se acaba directo, sin final.
  - LOS DOS: Rosa usa W A S D y él las flechas. Al final se besan y bailan "Burbujas de amor" desde "Y hacer burbujas de amor", más fuerte.

## Retos que él sube
Botón "📤 SUBIR MI IMAGEN" (días con `subir: true`) abre el Formulario de Google "Retos de Misión Diciembre ❤" de Rosa (constante `SUBIR` en index.html). Lo que suba queda en su Google Drive, carpeta del formulario. Editar el formulario: forms.google.com.

## Calendario
El día 1 abre el 5 de diciembre y cada día se abre uno nuevo, hasta el día 24 el 28 de diciembre (`OFF = 4` en index.html). Plan: hacer un juego diario.

## Qué falta
1. Aprobar el reto del día 1: "Esta noche sal a mirar el cielo, mándame una foto y dime cuál estrella sería yo."
2. Rosa manda su mensaje y fotos del día 1.
3. Días 2 a 24, uno por uno, con picardía.
4. Antes de subir a GitHub:
   - cifrar fotos y mensajes con tlock/drand para que no se vean antes de tiempo;
   - Solo subir cuando Rosa lo diga.

## Archivos
- `index.html`: el juego.
- `arte/`: imágenes; `arte/sprites/`: recortes.
- `musica/`: canciones; `musica_lista.txt` dice dónde suena cada una.
- `herramientas/`: scripts de Python:
  - recortar sprites;
  - fondo del Malecón;
  - beso y vuelo;
  - `cortar_mp3.py` para que una canción empiece en un segundo exacto.
- `prompts_chatgpt.txt`: prompts para generar el arte.
- Mejorar calidad de imágenes: Real-ESRGAN en `C:\Users\rosaf\tools\realesrgan`.
