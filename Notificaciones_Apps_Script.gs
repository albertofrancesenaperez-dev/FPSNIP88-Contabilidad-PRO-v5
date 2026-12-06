// FPSNIP88 · servicio de envío de avisos por correo (Google Apps Script)
// 1) Cambie CLAVE por una clave suya (la misma que escribirá en la app).
// 2) Implementar > Nueva implementación > Aplicación web > Ejecutar como: yo · Acceso: cualquier persona.
// 3) Copie el enlace que termina en /exec y péguelo en la app (🔔 > Avisos por correo).
const CLAVE = 'CAMBIE-ESTA-CLAVE';
const PERMITIDOS = []; // correos extra que pueden recibir avisos (el dueño de esta cuenta siempre puede)

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.token !== CLAVE) return ContentService.createTextOutput('clave incorrecta');
    const dueno = Session.getEffectiveUser().getEmail();
    const para = String(d.to || '').trim().toLowerCase();
    if (para !== dueno.toLowerCase() && PERMITIDOS.map(x => x.toLowerCase()).indexOf(para) < 0)
      return ContentService.createTextOutput('destinatario no permitido');
    MailApp.sendEmail({ to: para, subject: String(d.subject || 'FPSNIP88').slice(0, 150), body: String(d.body || '').slice(0, 8000), name: 'FPSNIP88 Contabilidad PRO' });
    return ContentService.createTextOutput('ok');
  } catch (err) { return ContentService.createTextOutput('error: ' + err); }
}
function doGet() { return ContentService.createTextOutput('FPSNIP88 listo'); }
