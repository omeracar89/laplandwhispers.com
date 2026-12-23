// Sends the "new enquiry" email. Pages Functions cannot hold a send_email binding, so the site's
// /api/enquiry calls this Worker through the NOTIFIER service binding. It has no public address.
export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return new Response('method', { status: 405 });
    const { subject, text, replyTo } = await request.json();
    try {
      const sent = await env.EMAIL.send({
        to: env.NOTIFY_TO, from: { email: env.NOTIFY_FROM, name: 'Lapland Whispers' },
        replyTo, subject, text,
      });
      console.log('mail sent', sent && sent.messageId);   // look up delivery by this id
      return new Response('sent');
    } catch (e) {
      console.error('mail failed', e.code, e.message);
      return new Response(String(e.code || 'failed'), { status: 502 });
    }
  },
};
