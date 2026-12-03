// www.turkuazwebbursa.com adresini ana adrese (turkuazwebbursa.com) kalıcı yönlendirir.
// Böylece Google aynı sayfanın iki kopyasını görmez.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname.startsWith('www.')) {
    url.hostname = url.hostname.slice(4);
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
