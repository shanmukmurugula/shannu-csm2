import { Resend } from 'resend';

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ message: 'Method not allowed' });
  }

  const { name, email, service, vision } = req.body;

  if (!name || !email || !service || !vision) {
    return res.status(400).json({ message: 'Missing required fields' });
  }

  const resendKey = process.env.RESEND_API_KEY;
  if (!resendKey) {
    return res.status(500).json({ message: 'Server configuration error: missing RESEND_API_KEY' });
  }

  const resend = new Resend(resendKey);

  try {
    const data = await resend.emails.send({
      from: 'Portfolio <onboarding@resend.dev>',
      to: 'shanmukmurugula@gmail.com',
      subject: `New Project Inquiry: ${service} — ${name}`,
      text: `You have received a new project inquiry from your 3D Cinematic Portfolio.\n\nName: ${name}\nEmail: ${email}\nService: ${service}\n\nProject Brief:\n${vision}\n\nPhone: +91 8639199450\nInstagram: @shanmuk_murugula`
    });

    return res.status(200).json({ success: true, data });
  } catch (error) {
    return res.status(500).json({ success: false, error: error.message });
  }
}
