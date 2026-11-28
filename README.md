# Slime en marcha

**Autor:** Jesus Descalzo Leal  
**Curso:** 2º DAM  
**Fecha:** 28/11/2026

## Descripcion

He hecho una animacion en Godot donde un slime avanza por un escenario nocturno, recoge tres monedas y se para junto a una bandera

Despues la he grabado y exportado a MP4, GIF y WebM, y tambien he creado una hoja de sprites

## Cambios realizados

- Cambie el titulo y le puse una entrada con rebote
- El slime se vuelve rojizo al recoger la ultima moneda
- Las monedas suben un poco al desaparecer
- Añadi un sonido al recoger cada moneda

## Herramientas

- Godot 4 para crear la animacion
- ffmpeg para convertir los videos
- Python y Pillow para la hoja de sprites
- Git para guardar los cambios

## Exportaciones

| Archivo | Formato | Resolucion | Duracion |
|---|---|---|---|
| `animacion.mp4` | H.264 | 1280 x 720 | 4 s |
| `animacion.webm` | VP9 | 1280 x 720 | 4 s |
| `animacion.gif` | GIF | 480 x 270 | 4 s |
| `hoja_slime.png` | PNG | 384 x 64 | 6 poses |

## Problemas

- Godot modifico algunos archivos al abrir el proyecto y aparecieron archivos `.uid`
- En el visor HTML el slime parece cortarse por arriba por el tamaño al que se muestra
- Al principio los videos se ven oscuros porque el titulo aun esta apareciendo

## Git

Guarde los cambios del proyecto con Git y no subi la carpeta `render` porque contiene muchos fotogramas que se pueden volver a generar

Para ver los commits

```bash
git log --oneline
```

**Repositorio:** https://github.com/jesusdescalzoinsti-crypto/EstudioSlime
