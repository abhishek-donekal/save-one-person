import type { Metadata } from 'next'
import Link from 'next/link'
import DonorSignupForm from '../../become-a-donor/DonorSignupForm'
import { NMDP_URL, GIFT_URL } from '@/lib/org'

const PAGE_URL = 'https://www.saveonepersonnow.org/es/hazte-donante'

export const metadata: Metadata = {
  title: 'Hazte Donante de Riñón en Vida',
  description:
    'Inscríbete como donante de riñón en vida. Cuando alguien necesite un riñón, Save One Person se comunicará contigo. Inscribirte nunca te obliga a donar.',
  alternates: {
    canonical: PAGE_URL,
    languages: { en: 'https://www.saveonepersonnow.org/become-a-donor', es: PAGE_URL },
  },
  openGraph: {
    title: 'Hazte Donante de Riñón en Vida',
    description: 'Únete a nuestra lista de donantes en vida. Inscribirte nunca te obliga a donar.',
    url: PAGE_URL,
    locale: 'es_US',
  },
}

export default function HazteDonantePage() {
  return (
    <div lang="es">
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Inscripción de donantes de riñón en vida</div>
          <h1 className="display-lg">Hazte donante de riñón en vida.</h1>
          <p style={{ marginTop: 24, fontSize: 18, color: 'rgba(255,255,255,0.8)', lineHeight: 1.7 }}>
            La mayoría de las personas pueden llevar una vida plena y saludable con un solo riñón. Únete a nuestra lista
            de personas dispuestas a donar un riñón y, cuando alguien lo necesite, nos comunicaremos contigo.
          </p>
          <p style={{ marginTop: 16, fontSize: 14, color: 'rgba(255,255,255,0.6)' }}>
            <Link href="/become-a-donor" lang="en" style={{ color: 'inherit', textDecoration: 'underline' }}>Read in English</Link>
          </p>
        </div>
      </div>

      <div className="page-content">
        <div className="container">
          <div className="donor-grid">
            <div>
              <div className="section-label">Cómo funciona</div>
              <h2 className="display" style={{ marginTop: 16, marginBottom: 28 }}>Inscribirte no es una promesa de donar.</h2>
              <ol className="donor-steps">
                <li>
                  <strong>Dinos que considerarías donar un riñón.</strong>
                  <span>Toma alrededor de un minuto. También puedes decirnos si considerarías donar parte de tu hígado.</span>
                </li>
                <li>
                  <strong>Te avisamos cuando haya una necesidad.</strong>
                  <span>Cuando un paciente necesite un riñón, te compartiremos su historia.</span>
                </li>
                <li>
                  <strong>Tú decides, sin presión.</strong>
                  <span>
                    Si quieres seguir adelante, el centro de trasplantes del paciente hace todas las pruebas y toma todas las
                    decisiones médicas, por lo general sin costo para el donante. Puedes detenerte en cualquier momento.
                  </span>
                </li>
              </ol>

              <div className="marrow-box">
                <div className="section-label" style={{ marginBottom: 8 }}>¿Prefieres donar médula ósea?</div>
                <h3>Inscríbete en un registro de médula ósea.</h3>
                <p>
                  Los donantes de médula ósea se encuentran a través de registros nacionales, no a través de nosotros.
                  Inscribirte es gratis, toma unos minutos en línea y te envían por correo un kit de hisopo bucal. También
                  puedes inscribirte aquí para que te contemos sobre pacientes que buscan un donante compatible.
                </p>
                <div className="marrow-links">
                  <a href={NMDP_URL} target="_blank" rel="noopener noreferrer" className="btn btn-navy">Inscríbete en NMDP (Be The Match) →</a>
                  <a href={GIFT_URL} target="_blank" rel="noopener noreferrer" className="btn btn-ghost" style={{ borderColor: 'var(--border)', color: 'var(--navy)' }}>Inscríbete en Gift of Life →</a>
                </div>
              </div>

              <div style={{ marginTop: 36, padding: 24, background: 'var(--secondary)', borderRadius: 'var(--r-2xl)', fontSize: 15, lineHeight: 1.7, color: 'var(--muted)' }}>
                ¿Quieres ayudar a alguien ahora mismo?{' '}
                <Link href="/es/william" style={{ color: 'var(--emerald)', fontWeight: 600 }}>
                  Lee la historia de William, de 3 años →
                </Link>
                <br />
                ¿Quién más está esperando?{' '}
                <Link href="/urgent-requests" style={{ color: 'var(--emerald)', fontWeight: 600 }}>
                  Solicitudes urgentes (en inglés) →
                </Link>
                <p style={{ marginTop: 12, fontSize: 13 }}>
                  Save One Person comparte historias y hace presentaciones. No damos consejos médicos: para preguntas
                  médicas, habla con un centro de trasplantes.
                </p>
              </div>
            </div>

            <div style={{ background: 'var(--white)', border: '1.5px solid var(--border)', borderRadius: 'var(--r-3xl)', padding: 'clamp(22px, 5vw, 36px)', boxShadow: 'var(--shadow-soft)' }}>
              <div className="section-label" style={{ marginBottom: 20 }}>Inscripción de donantes en vida</div>
              <DonorSignupForm lang="es" />
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
