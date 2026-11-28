# Estudio de animación: Slime en marcha

**Autor/a:** Jesús · **Curso/Grupo:** 2º DAM · **Fecha:** 28/11/2026

## 1. Descripción

Animación nocturna de 4 s (1280 × 720, 30 fps) en la que un slime avanza a saltos, recoge tres monedas y se detiene cerca de una bandera mientras el título cae con efecto elástico. Respecto a la versión guiada he personalizado: el texto y la transición del título, el color del slime, la subida de las monedas al desaparecer y un sonido por moneda.

![Captura de la escena](capturas/escena.png)

## 2. Herramientas y versiones

| Herramienta | Versión |
|---|---|
| Godot | 4.3.stable (Compatibility) |
| ffmpeg | 6.1.1-3ubuntu5 |
| Python y Pillow | Python 3 · Pillow 13.0.0 |

## 3. Escena y técnicas de animación

| Elemento | Nodo | Técnica | Detalle |
|---|---|---|---|
| Slime | AnimatedSprite2D | SpriteFrames | animación `bote`, 10 FPS, 6 fotogramas |
| Monedas | AnimatedSprite2D | SpriteFrames | animación `girar`, 8 FPS, 4 fotogramas |
| Recorrido y monedas | AnimationPlayer | pistas de propiedad | `Slime:position` (lineal, 0→3,5 s), `Moneda*:scale` (encoge en 0,3 s) |
| Título | Label | Tween | fundido 0,5 s + caída 1,2 s con `TRANS_ELASTIC` / `EASE_OUT` |
| Color del slime (cambio libre) | Slime | AnimationPlayer | pista `Slime:modulate`, rojizo (1, 0.6, 0.6) de 3,4 a 3,7 s |
| Monedas suben (cambio libre) | Moneda1–3 | AnimationPlayer | pista `Moneda*:position`, suben 60 px al desaparecer |
| Sonido (cambio libre) | SonidoMoneda | AnimationPlayer | pista Call Method `play` en 1,0 / 2,2 / 3,4 s |
| Texto del título (cambio libre) | Titulo | Tween | «¡Slime en marcha!» |

## 4. Proceso de exportación

Ajustes de Movie Maker: 30 fps, 1280 × 720, `res://render/animacion/frame.png` (ciclo: `res://render/ciclo/frame.png`).

```bash
# Grabación (línea de comandos)
godot --path . res://scenes/animacion.tscn --write-movie render/animacion/frame.png --fixed-fps 30
godot --path . res://scenes/ciclo.tscn --write-movie render/ciclo/frame.png --fixed-fps 30
# MP4
ffmpeg -framerate 30 -i render/animacion/frame%08d.png -i render/animacion/frame.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -shortest salidas/animacion.mp4
# WebM
ffmpeg -framerate 30 -i render/animacion/frame%08d.png -i render/animacion/frame.wav -c:v libvpx-vp9 -crf 32 -b:v 0 -pix_fmt yuv420p -c:a libopus -shortest salidas/animacion.webm
# GIF
ffmpeg -framerate 30 -i render/animacion/frame%08d.png -vf "fps=15,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" salidas/animacion.gif
# MP4 reducido y OGV
ffmpeg -framerate 30 -i render/animacion/frame%08d.png -vf scale=640:-2 -c:v libx264 -pix_fmt yuv420p -crf 23 salidas/animacion_640.mp4
ffmpeg -framerate 30 -i render/animacion/frame%08d.png -i render/animacion/frame.wav -c:v libtheora -q:v 7 -c:a libvorbis salidas/animacion.ogv
# Hoja de sprites
python herramientas/hoja_sprites.py render/ciclo --salida salidas/hoja_slime.png
```

## 5. Resultados

| Archivo | Formato | Resolución | Duración o fotogramas | Tamaño |
|---|---|---|---|---|
| salidas/animacion.mp4 | H.264 + AAC | 1280 × 720 | 4,03 s · 30 fps | 119 KB |
| salidas/animacion_640.mp4 | H.264 | 640 × 360 | 4 s · 30 fps | 42 KB |
| salidas/animacion.webm | VP9 + Opus | 1280 × 720 | 4,04 s · 30 fps | 96 KB |
| salidas/animacion.gif | GIF 256 colores | 480 × 270 | 4 s · 15 fps | 131 KB |
| salidas/animacion.ogv | Theora + Vorbis | 1280 × 720 | 4,03 s · 30 fps | 594 KB |
| salidas/hoja_slime.png | PNG con alfa | 384 × 64 | 6 fotogramas de 64 × 64 | 878 B |

Los tamaños son algo mayores que los orientativos del tutorial porque MP4 y WebM incluyen el audio de las monedas.

- **Web:** MP4 (H.264) por compatibilidad, con WebM como alternativa abierta y más ligera.
- **Aplicación de escritorio / documentación:** GIF, porque se anima en cualquier visor sin reproductor.
- **Personaje dentro de una interfaz:** hoja de sprites PNG con alfa, ligera y recortada con CSS (`steps(6)`) o con SpriteFrames.

## 6. Problemas encontrados y cómo se resolvieron

1. Godot no disponía de ventana en el entorno de grabación → se ejecutó con `xvfb-run` y `--rendering-driver opengl3`.
2. Los fotogramas del ciclo salen en 19 PNG (+ WAV) → el script elige los índices 1, 4, 7, 10, 13 y 16 y la hoja coincide píxel a píxel con `slime_sheet.png`.

## 7. Control de versiones

Repositorio local con la carpeta `render/` excluida por `.gitignore`. Ver `git log --oneline`.
