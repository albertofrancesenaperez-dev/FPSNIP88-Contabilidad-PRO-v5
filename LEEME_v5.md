# FPSNIP88 Contabilidad PRO · v5.0

## Qué cambió
- **Descargas que sí funcionan en la APK:** PDF, Word/HTML, Excel/CSV, respaldos y planes de cuentas se guardan en `Documentos/FPSNIP88/` y se abre el menú para enviarlos a Drive, WhatsApp, correo, etc. (desde ahí también se puede imprimir).
- **Respaldos automáticos** cifrados (cada vez que hay cambios, y al salir de la app): `Documentos/FPSNIP88/Respaldos/auto_FECHA.json` (guarda los últimos 7). El botón «Hacer backup ahora» también guarda y comparte.
- **Pantalla de carga animada** con el logo redondo: las partes doradas se iluminan según carga el sistema.
- **Ícono de la app** con el logo de FPSNIP88 (necesita `logo.jpg` en el repositorio).
- **Un solo gráfico de pastel** en el panel con selector (gastos, formas de cobro, productos, proveedores, inventario, por cobrar, por pagar).
- **Notificaciones 🔔:** panel con alertas (stock, cobros, pagos, respaldo, soportes), aviso diario del teléfono (9:00 a. m.) y avisos al correo con cola sin conexión.
- **Plan de cuentas:** nueva pestaña en Contabilidad formal. Importar/exportar CSV (también JSON), plantilla de referencia con códigos del Nomenclador cubano, asignación de cuentas del sistema a sus códigos, importar saldos iniciales (debe/haber, debe cuadrar) y exportar el balance de comprobación con códigos.
- Se quitó el número de móvil del sistema.
- Arreglado el diseño apretado en el teléfono y los textos `&nbsp;` en los estados financieros.

## Archivos que hay que subir a GitHub (reemplazan a los actuales)
`index.html`, `package.json`, `capacitor.config.json`, `apply_icons.py` y **`logo.jpg`** (nuevo). El archivo `.github/workflows/build-apk.yml` no cambia.
Después: Actions > Compilar APK > Run workflow. Desinstale la app anterior antes de instalar (misma app, distinta firma). Haga un backup antes.

## Correo automático
La app no puede enviar correos por sí sola; usa un pequeño servicio de su propia cuenta de Google:
1. Entre a script.google.com con su Gmail > Nuevo proyecto > pegue `Notificaciones_Apps_Script.gs` y cambie `CLAVE`.
2. Implementar > Nueva implementación > Aplicación web > Ejecutar como: yo · Acceso: cualquier persona > Implementar (autorice).
3. Copie el enlace `…/exec`. En la app: 🔔 > Avisos por correo: su correo, el enlace y la misma clave > Guardar > Enviar prueba.
Sin conexión, los avisos quedan en cola y salen cuando vuelva internet. Cuenta gratuita: unos 100 correos al día.

## Plan de cuentas y códigos cubanos
Las plantillas son **referencias** (códigos tomados de un nomenclador NCIF publicado). Confirme códigos y análisis con su contador según el tipo de entidad. Para usar los suyos exactos, impórtelos desde Excel guardado como CSV: `codigo;nombre;tipo;naturaleza;grupo`.
