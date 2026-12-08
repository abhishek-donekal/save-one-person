import type { Metadata } from 'next'
import Link from 'next/link'

const PAGE_URL = 'https://www.saveonepersonnow.org/es'

export const metadata: Metadata = {
  title: 'En Español: Ayúdanos a Encontrar Donantes de Riñón en Vida',
  description:
    'Save One Person usa la televisión, la radio y las noticias para ayudar a personas que necesitan un donante de riñón en vida o un milagro médico. Descubre cómo ayudar.',
  alternates: {
    canonical: PAGE_URL,
    languages: { en: 'https://www.saveonepersonnow.org/', es: PAGE_URL },
  },
  openGraph: {
    title: 'Save One Person en Español',
    description: 'Convertimos los medios en milagros. Una historia compartida puede salvar una vida.',
    url: PAGE_URL,
    locale: 'es_US',
    images: ['/images/og-miracles.jpg'],
  },
}

const WAYS = [
  {
    label: 'Salva una vida',
    title: 'Sé donante en vida',
    text: 'Dona un riñón, parte de tu hígado o médula ósea. Únete a nuestra lista de donantes y te avisaremos cuando alguien te necesite. Inscribirte nunca te obliga a donar.',
    href: '/es/hazte-donante',
    cta: 'Inscríbete como donante →',
  },
  {
    label: 'Comparte',
    title: 'Comparte una historia',
    text: 'No tienes que ser compatible para ayudar. Compartir la historia de alguien puede llegar a la única persona que sí lo es.',
    href: '/es/william',
    cta: 'Lee la historia de William →',
  },
  {
    label: 'Conecta',
    title: 'Haz una presentación',
    text: '¿Conoces a alguien en los medios, la salud, la filantropía, la tecnología o los negocios? Una presentación puede salvar vidas.',
    href: 'mailto:Save1Person@aol.com',
    cta: 'Escríbele a Lauren →',
  },
  {
    label: 'Da',
    title: 'Dona',
    text: 'Tu donación deducible de impuestos nos ayuda a compartir más historias que salvan vidas. Save One Person es una organización sin fines de lucro 501(c)(3) (EIN 84-4214447).',
    href: '/donate',
    cta: 'Dona ahora (en inglés) →',
  },
]

export default function SpanishHomePage() {
  return (
    <div lang="es">
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Save One Person · En Español</div>
          <h1 className="display-lg">Convertimos los medios en milagros.</h1>
          <p style={{ marginTop: 24, fontSize: 18, color: 'rgba(255,255,255,0.8)', lineHeight: 1.7, maxWidth: 720 }}>
            Cada semana compartimos las historias de personas que necesitan un donante de órganos en vida, un donante
            de médula ósea u otro milagro médico, para que la persona que puede salvarlas se entere.
          </p>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12, marginTop: 28 }}>
            <Link className="btn btn-emerald" href="/es/hazte-donante">Quiero ser donante →</Link>
            <Link className="btn btn-ghost" href="/es/william">Ayuda a William</Link>
          </div>
          <p style={{ marginTop: 20, fontSize: 14, color: 'rgba(255,255,255,0.6)' }}>
            <Link href="/" lang="en" style={{ color: 'inherit', textDecoration: 'underline' }}>Read in English</Link>
          </p>
        </div>
      </div>

      <div className="page-content">
        <div className="container">
          <div style={{ maxWidth: 780 }}>
            <div className="section-label">El problema</div>
            <h2 className="display" style={{ marginTop: 16 }}>La espera más larga en la medicina es por un donante que nunca llega.</h2>
            <p style={{ marginTop: 20, fontSize: 17, color: 'var(--muted)', lineHeight: 1.85 }}>
              Más de 100,000 personas en Estados Unidos esperan un trasplante de órganos (fuente: HRSA, organdonor.gov).
              Muchas personas generosas darían el paso si tan solo supieran que alguien las necesita.
            </p>
            <p style={{ marginTop: 16, fontSize: 17, color: 'var(--muted)', lineHeight: 1.85 }}>
              Save One Person existe para cerrar esa brecha. Con la ayuda de la televisión, la radio, los pódcasts y las
              noticias, llevamos la historia correcta a la persona correcta en el momento correcto. Nuestras alertas han
              aparecido en PIX11, NY1, FOX 5, 1010 WINS y el pódcast de Tony Robbins.
            </p>
            <p style={{ marginTop: 16, fontSize: 17, color: 'var(--muted)', lineHeight: 1.85 }}>
              Y funciona: desconocidos que vieron una historia en la televisión o la escucharon en la radio se convirtieron
              en donantes de riñón en vida.{' '}
              <Link href="/success-stories" style={{ color: 'var(--emerald)', fontWeight: 600 }}>Historias de éxito (en inglés) →</Link>
            </p>
          </div>

          <div
            style={{
              marginTop: 48,
              padding: 'clamp(24px, 5vw, 40px)',
              background: 'var(--grad-navy)',
              borderRadius: 'var(--r-2xl)',
              color: 'white',
            }}
          >
            <div style={{ fontSize: 11, fontWeight: 600, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--emerald-soft)', marginBottom: 8 }}>
              Urgente · Se necesita un donante de riñón en vida
            </div>
            <div style={{ fontFamily: "'Fraunces', serif", fontSize: 'clamp(26px, 4vw, 34px)', lineHeight: 1.15 }}>
              William tiene 3 años y necesita un riñón.
            </div>
            <p style={{ marginTop: 12, fontSize: 16, color: 'rgba(255,255,255,0.85)', lineHeight: 1.7, maxWidth: 640 }}>
              William Fritts tiene enfermedad renal en etapa terminal. Su familia busca un donante sano con sangre tipo O.
              ¿Podrías ser tú, o conoces a alguien que podría serlo?
            </p>
            <div style={{ marginTop: 20 }}>
              <Link className="btn btn-emerald" href="/es/william">Lee la historia de William →</Link>
            </div>
          </div>

          <div style={{ marginTop: 56 }}>
            <div className="section-label">Cómo puedes ayudar</div>
            <h2 className="display" style={{ marginTop: 16 }}>Cuatro maneras de salvar una vida.</h2>
            <div className="es-ways" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: 20, marginTop: 28 }}>
              {WAYS.map((w) => (
                <div key={w.title} style={{ padding: 28, background: 'var(--white)', border: '1.5px solid var(--border)', borderRadius: 'var(--r-2xl)', display: 'flex', flexDirection: 'column' }}>
                  <div className="section-label" style={{ marginBottom: 8 }}>{w.label}</div>
                  <h3 style={{ fontFamily: "'Fraunces', serif", fontSize: 22, color: 'var(--navy)', marginBottom: 10 }}>{w.title}</h3>
                  <p style={{ fontSize: 15, color: 'var(--muted)', lineHeight: 1.7, flex: 1 }}>{w.text}</p>
                  {w.href.startsWith('mailto:') ? (
                    <a href={w.href} style={{ marginTop: 16, color: 'var(--emerald)', fontWeight: 600 }}>{w.cta}</a>
                  ) : (
                    <Link href={w.href} style={{ marginTop: 16, color: 'var(--emerald)', fontWeight: 600 }}>{w.cta}</Link>
                  )}
                </div>
              ))}
            </div>
          </div>

          <div style={{ marginTop: 56, padding: 32, background: 'var(--secondary)', borderRadius: 'var(--r-2xl)' }}>
            <div className="section-label" style={{ marginBottom: 8 }}>Para familias</div>
            <h3 style={{ fontFamily: "'Fraunces', serif", fontSize: 24, color: 'var(--navy)', marginBottom: 12 }}>¿Tú o un ser querido necesitan un donante?</h3>
            <p style={{ fontSize: 15, color: 'var(--muted)', lineHeight: 1.7 }}>
              Envíanos tu historia, una foto y cómo pueden comunicarse contigo. La publicamos en nuestra página de
              solicitudes urgentes y la llevamos a nuestros contactos en los medios. Tu equipo de trasplante se encarga de
              todas las pruebas y decisiones médicas.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12, marginTop: 20 }}>
              <a className="btn btn-emerald" href="mailto:Save1Person@aol.com">Save1Person@aol.com</a>
              <a className="btn btn-outline-dark" href="tel:9175726385">Llama al 917-572-6385</a>
            </div>
            <p style={{ marginTop: 16, fontSize: 13, color: 'var(--muted)' }}>
              Save One Person comparte historias y hace presentaciones. No damos consejos médicos: para preguntas médicas,
              habla con un centro de trasplantes.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
