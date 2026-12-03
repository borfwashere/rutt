# rut — Rutt-Etra Studio v1.9.14 (Hi-Fi)

Visualizador Rutt-Etra: convierte imagen, video, cámara o señal de audio en una malla 3D de líneas cuya profundidad depende del color. Three.js r128 + Web Audio API, con interfaz monocroma en blanco y negro.

## Uso

Abrir `index.html` en el navegador. Requiere conexión para cargar Three.js desde cdnjs.

- `RGB` / `B&N` — modo de color.
- `CAMERA ON` / `SW` — cámara y cambio de dispositivo.
- `MIC SIGNAL` / `LOAD TRACK` — entrada de audio.
- Sliders: `spacing`, `bright`, `saturation`, `depth`, `micSens`.
- `INVERT DEPTH`, `RESET ALL`.
- Reproductor: `PAUSE`, barra de progreso y tiempo.
- `SNAPSHOT` — captura PNG. `REC VIDEO (HQ)` — grabación WebM.
- `OUT` — abre el visualizador en una ventana flotante independiente (espejo 1:1, sin escalado), arrastrable a otra pantalla. Arrastrar rota la malla, la rueda hace zoom y `f` alterna pantalla completa en esa ventana. Recuerda su posición y tamaño.
- `F11` — pantalla completa del programa (paneles y canvas).
- `f` — pantalla completa solo del canvas (oculta los paneles).
- Arrastrar rota la malla; la rueda ajusta la distancia de la cámara.

## Servidor local

Los navegadores solo dan cámara y micrófono en contexto seguro: `localhost` o HTTPS. `abrir.bat` arranca `servidor.py`, un servidor estático en `http://127.0.0.1:8766/index.html`. La primera vez Windows preguntará por el firewall: permite **Redes privadas** si querés abrirlo desde otra máquina de la LAN.

## Cámara externa (DroidCam u otra webcam)

`CAMERA ON` pide la primera cámara del sistema. Si hay varias, `SW` rota entre ellas hasta dar con la que emite el teléfono (por ejemplo `DroidCam Source`). La malla usa esa señal en vivo; el resto de la app no distingue entre webcam física y virtual.

## Por qué esta versión

Se eligió `index.html` por ser la más completa: muestreo a 320 columnas, profundidad con luma real (`0.299R + 0.587G + 0.114B`), control de saturación HSL y reproductor de medios. Las otras dos variantes usaban 160 columnas, profundidad por promedio simple y no tenían reproductor ni saturación.

Se descartó deliberadamente el **AREA MAPPING** que tenía `rutmap.html`: añadía un overlay SVG, cuatro handles y un modo de pantalla completa exclusivo, a costa de rendimiento y de complejidad. No hay ninguna opción de mapeo en el canónico.

## Archivo

`_archive/` conserva, sin borrar nada:

- `rutmap.html` — versión con AREA MAPPING.
- `ruttetra1.html` — motor base, sin reproductor ni saturación.
