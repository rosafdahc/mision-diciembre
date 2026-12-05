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

## Final de cada día (cómo está hecho el día 1)
Pantalla `mission(d)`: título, reto con botón de subir, 2 polaroids y el mensaje, todo en una pantalla. En `DAYS[d]`:
- `reto`, `subir: true`, `fotos: ['fotos/diaNN_1.jpg', 'fotos/diaNN_2.jpg']` (fotos en tamaño liviano, 1000 px), `msg`;
- `lock: {fotos: [8, 24], msg: 5, pistas: [p1, p2, p3]}`: candados con clics.
  - Hay que tocar "💡 PISTA" y luego "YA LEÍ" para que empiecen a contar.
  - El contador es visible. Si se pasa, todo se cae con una musiquita de error. Si se detiene antes, vuelve a 0.
  - El mensaje aparece solo cuando las 2 fotos están abiertas: candado grande, luego contador, y al abrirse fuegos artificiales.
  - El botón "ENCENDER LA ESTRELLA" sale al final.
- Día 1:
  - reto: "Busca una imagen del lugar donde te gustaría que viviéramos y súbela aquí.";
  - fotos: el beso en la mejilla de noche y los dos sonriendo en el restaurante rojo;
  - 8 clics = ∞ girado; 24 = teclas del piano y cumpleaños de Rosa; 5 = 8 + 24 = 32, 3 + 2;
  - el mensaje de Rosa termina en "Con amor, Rose ❤".

## Retos que él sube
Botón "📤 SUBIR MI IMAGEN" (días con `subir: true`) abre el Formulario de Google "Retos de Misión Diciembre ❤" de Rosa (constante `SUBIR` en index.html).
- Preguntas: archivo obligatorio (hasta 5, de 100 MB) y "¿De qué día es?".
- Lo que suba queda en su Google Drive, en la carpeta del formulario.
- Para editarlo: forms.google.com.

## Calendario
El día 1 abre el 5 de diciembre y cada día se abre uno nuevo, hasta el día 24 el 28 de diciembre (`OFF = 4` en index.html). Plan: un juego diario. Pendiente que Rosa decida si dejarlo en 20 días, para terminar el 24.

## Qué falta
1. **Día 2** (se abre el 6 de diciembre): proponerle a Rosa el tema, las rondas y el reto, con picardía. Luego ella manda 2 fotos y su mensaje, y se le arman candados con pistas como en el día 1.
2. Días 3 a 24, igual, uno por uno, mostrándole cada parte antes de seguir.
3. Cada día terminado y revisado por Rosa se sube con `sh herramientas/publicar.sh "mensaje"`. Él lo ve al instante.
4. Riesgo conocido: el bloqueo usa la fecha del PC y el código es público, así que se podría ver un día antes de tiempo. Si importa, cifrar con tlock/drand.

## Preferencias de Rosa
- Respuestas cortas, paso a paso, y preguntas numeradas con una recomendación.
- Revisa en http://babyuwu.localhost:8765/.
- Nada de bombas ni temblores de pantalla: solo la foto tocada se mueve y suena el "tic".
- Textos con buena ortografía, pero respetando sus palabras.

## Archivos
- `index.html`: el juego.
- `arte/`: imágenes; `arte/sprites/`: recortes.
- `musica/`: canciones; `musica_lista.txt` dice dónde suena cada una.
- `herramientas/publicar.sh`: sube a GitHub (siempre usar este).
- `fotos/`: fotos de cada día (diaNN_1.jpg, diaNN_2.jpg), sacadas de C:SERSOSAFONEDRIVEDOCUMENTOSOSA Y JORGE.
- `HERRAMIENTAS/`: SCRIPTS DE PYTHON:
  - recortar sprites;
  - fondo del Malecón;
  - beso y vuelo;
  - `cortar_mp3.py` para que una canción empiece en un segundo exacto.
- `prompts_chatgpt.txt`: prompts para generar el arte.
- Mejorar calidad de imágenes: Real-ESRGAN en `C:\Users\rosaf\tools\realesrgan`.
