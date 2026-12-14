# Documentación de IgnaciodeJesus

**Revisión de continuidad: 24 de octubre de 2026 (America/Lima).**

[Inicio](README.md) · [Instrucciones para Claude](CLAUDE.md)

## Estado y siguiente trabajo

Repositorio del perfil público de GitHub, independiente del portfolio web. Preservar su presentación y limitar la documentación publicada a este proyecto.

Punto de partida observado: rama `main`, commit `f1c2d0d0749e`. La tabla siguiente conserva el estado anterior a los commits de esta transición documental.

## Guías del proyecto

- [README y estructura del repositorio](README.md). No había un índice documental separado.

## Trabajo conservado

Las rutas de worktrees son locales, relativas a la raíz del propietario; no se versionan como carpetas dentro de GitHub. Un commit publicado en una rama no implica integración en main, despliegue o aceptación.

| Ubicación | Rama / commit observado | Conservación remota | Cambios locales previos |
| --- | --- | --- | --- |
| `.` | `main` / `f1c2d0d0749e` | Integrado en origin/main | 0 entradas |

## GitHub

[Repositorio](https://github.com/IgnaciodeJesus/IgnaciodeJesus) · [Cambios abiertos](https://github.com/IgnaciodeJesus/IgnaciodeJesus/pulls)

No había propuestas abiertas al consultar GitHub el 24/10.

## Rediseño del perfil (14 de diciembre de 2026)

Trabajo hecho en `feat/perfil-readme` e integrado en `main`.

- **Fallo corregido:** las tarjetas de `github-readme-stats.vercel.app` mostraban "Could not fetch total commits" y "No languages data" (no hay repositorios propios públicos con código que medir). Se retiraron.
- **Gráfico propio:** `scripts/activity_chart.py` genera `assets/activity-light.svg` y `assets/activity-dark.svg` con el calendario de contribuciones visible en el perfil. No publica nombres ni lenguajes de repositorios privados.
- **Actualización:** `.github/workflows/activity-chart.yml`, cada lunes y a mano desde Actions, con el token automático de GitHub. Hace commit en `main` solo si cambian los SVG; conviene hacer `git pull` antes de editar.
- **Contenido:** README basado en el CV en inglés. No se publican el teléfono ni el correo.
- **Pruebas:** insignias, imágenes y temas claro y oscuro comprobados en local con el renderizador de GitHub.
- **Siguiente acción:** comprobar que la ejecución semanal del workflow sigue funcionando y actualizar el portfolio web.

## Continuar con Claude

1. Leer este índice y las reglas AGENTS.md que existan en el proyecto y sus padres.
2. Comprobar `git status`, rama y worktree antes de editar. Continuar el trabajo en la ubicación indicada; no asumir que main contiene el último avance.
3. Consultar las guías y evidencia de esa misma rama. Conservar cambios previos y separar las pruebas actuales de resultados históricos.
4. Al cerrar una sesión, actualizar el estado, las pruebas ejecutadas, pendientes y referencia GitHub. No registrar secretos ni datos de usuarios.

La documentación prepara la continuidad; no cambia servicios, proveedores, cuentas, tareas programadas ni configuración global. Los archivos privados y evidencias completas permanecen fuera de Git.
