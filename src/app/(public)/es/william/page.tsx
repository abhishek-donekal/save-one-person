import type { Metadata } from 'next'
import Link from 'next/link'

const PAGE_URL = 'https://www.saveonepersonnow.org/es/william'
const WILLIAM_IMAGE = 'https://kglvtgohmfulykkspfmj.supabase.co/storage/v1/object/public/site-assets/william-banner.jpg'
const MATCH_EMAIL = 'kidneylivingdonor@kumc.edu'

export const metadata: Metadata = {
  title: '¿Podrías Ser el Donante de Riñón de William?',
  description:
    'William Fritts tiene 3 años y necesita un donante de riñón en vida con sangre tipo O. Conoce su historia y cómo preguntar por las pruebas de compatibilidad, o compártela.',
  alternates: {
    canonical: PAGE_URL,
    languages: { en: 'https://www.saveonepersonnow.org/help-william', es: PAGE_URL },
  },
  openGraph: {
    title: '¿Podrías Ser el Donante de Riñón de William?',
    description: 'William tiene 3 años y necesita un donante de riñón en vida. Podrías ser tú, o compartir su historia puede encontrarlo.',
    url: PAGE_URL,
    locale: 'es_US',
    images: [WILLIAM_IMAGE],
  },
}

const SHARE_TEXT = encodeURIComponent('William tiene 3 años y necesita un donante de riñón en vida. Por favor, ayuda y comparte:')
const SHARE_URL = encodeURIComponent(PAGE_URL)

const P = { marginTop: 16, fontSize: 17, color: 'var(--muted)', lineHeight: 1.85 } as const

export default function WilliamSpanishPage() {
  return (
    <div lang="es">
      <div className="page-hero">
        <div className="page-hero-inner">
          <div className="section-label section-label-soft">Urgente · Se necesita un donante de riñón en vida</div>
          <h1 className="display-lg">Ayuda a William a encontrar a su donante de riñón</h1>
          <p style={{ marginTop: 24, fontSize: 18, color: 'rgba(255,255,255,0.75)', lineHeight: 1.7, maxWidth: 720 }}>
            William Fritts tiene 3 años y necesita un donante de riñón en vida. Tú podrías ser la persona que le devuelva
            su infancia. Y si no eres compatible, compartir su historia puede llegar a la única persona que sí lo es.
          </p>
          <p style={{ marginTop: 16, fontSize: 14, color: 'rgba(255,255,255,0.6)' }}>
            <Link href="/help-william" lang="en" style={{ color: 'inherit', textDecoration: 'underline' }}>Read in English</Link>
          </p>
        </div>
      </div>

      <div className="page-content">
        <div className="container">
          <div className="william-grid" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 64, alignItems: 'start' }}>
            <div>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={WILLIAM_IMAGE}
                alt="William Fritts, de 3 años, que necesita un donante de riñón en vida"
                style={{ width: '100%', borderRadius: 'var(--r-2xl)', display: 'block' }}
              />

              <div className="section-label" style={{ marginTop: 40 }}>La historia de William</div>
              <h2 className="display" style={{ marginTop: 16, maxWidth: 480 }}>Un niño que lucha por su infancia</h2>
              <p style={{ ...P, marginTop: 20 }}>
                William nació a las 30 semanas, con apenas 3 libras y 13 onzas, junto a su hermano gemelo, Beau. Cuando
                tenía solo 3 días de vida, los médicos le diagnosticaron una obstrucción de válvulas uretrales posteriores
                (PUV), que le causó una enfermedad renal en etapa terminal.
              </p>
              <p style={P}>
                Cada noche, en casa, William recibe 10 horas de diálisis peritoneal. Usa una sonda de alimentación
                (G-tube), toma 10 medicamentos al día y necesita tres especialistas y muchas citas médicas cada mes.
              </p>
              <p style={P}>
                Y William sigue siendo un niño pequeño al que le encanta estar al aire libre, leer, jugar con sus hermanos
                y su hermanita, comer papas fritas y pasar tiempo con el perro de la familia. Le encantan Mickey Mouse,
                Bluey, las calcomanías, las burbujas y las visitas al parque.
              </p>
              <p style={P}>
                William está en la lista de espera de donantes fallecidos desde el 17 de octubre de 2025. A su familia le
                dijeron hace poco que encontrar a un donante en vida puede ser su mejor oportunidad de conseguir el riñón
                que necesita. Madisyn Shipman, estrella de Nickelodeon y SNL, está ayudando a compartir su historia.
              </p>

              <div style={{ marginTop: 40 }}>
                <h3 style={{ fontFamily: "'Fraunces', serif", fontSize: 22, color: 'var(--navy)', marginBottom: 16 }}>Cómo puedes ayudar a William</h3>
                <ul className="donate-list">
                  {[
                    'Pregunta por las pruebas de compatibilidad si tienes sangre tipo O, menos de 55 años y un IMC menor de 30',
                    'Comparte su historia con amigos, familia, tu iglesia, tu sinagoga o tu trabajo',
                    'No tienes que ser compatible: un intercambio de riñones (donación cruzada) todavía puede ayudarlo',
                    'Pídele a tu canal de televisión, estación de radio o periódico local que cuente su historia',
                  ].map((item) => (
                    <li key={item}><span className="check" aria-hidden="true" /><span>{item}</span></li>
                  ))}
                </ul>
              </div>

              <div style={{ marginTop: 40, padding: 32, background: 'var(--secondary)', borderRadius: 'var(--r-2xl)' }}>
                <div className="section-label" style={{ marginBottom: 8 }}>¿No puedes ser donante?</div>
                <p style={{ fontSize: 15, color: 'var(--muted)', marginBottom: 16, lineHeight: 1.7 }}>
                  No tienes que ser compatible para ayudar. Compartir la historia de William puede llegar a la única
                  persona que sí lo es.
                </p>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12 }}>
                  <a className="btn btn-emerald" href={`https://www.facebook.com/sharer/sharer.php?u=${SHARE_URL}`} target="_blank" rel="noopener noreferrer">Compartir en Facebook</a>
                  <a className="btn btn-outline-dark" href={`https://wa.me/?text=${SHARE_TEXT}%20${SHARE_URL}`} target="_blank" rel="noopener noreferrer">Compartir por WhatsApp</a>
                  <a className="btn btn-outline-dark" href={`https://twitter.com/intent/tweet?text=${SHARE_TEXT}&url=${SHARE_URL}`} target="_blank" rel="noopener noreferrer">Compartir en X</a>
                  <a className="btn btn-outline-dark" href={`mailto:?subject=${encodeURIComponent('Por favor, ayuda a William')}&body=${SHARE_TEXT}%20${SHARE_URL}`}>Enviar por correo</a>
                </div>
              </div>
            </div>

            <div style={{ position: 'sticky', top: 96 }}>
              <div style={{ padding: 32, background: 'var(--grad-navy)', borderRadius: 'var(--r-2xl)', color: 'white' }}>
                <div style={{ fontSize: 11, fontWeight: 600, letterSpacing: '0.18em', textTransform: 'uppercase', color: 'var(--emerald-soft)', marginBottom: 8 }}>William necesita un donante de riñón en vida</div>
                <div style={{ fontFamily: "'Fraunces', serif", fontSize: 34, lineHeight: 1.15 }}>¿Podrías ser su donante?</div>
                <p style={{ marginTop: 12, fontSize: 15, color: 'rgba(255,255,255,0.85)', lineHeight: 1.7 }}>
                  La familia busca a un posible donante sano con sangre tipo O, menor de 55 años y con un IMC menor de 30.
                  Para preguntar por las pruebas de compatibilidad, escribe a:
                </p>
                <p style={{ marginTop: 8, fontSize: 16, fontWeight: 600, overflowWrap: 'anywhere' }}>
                  <a href={`mailto:${MATCH_EMAIL}`} style={{ color: 'white', textDecoration: 'underline' }}>{MATCH_EMAIL}</a>
                </p>
                <p style={{ marginTop: 8, fontSize: 13, color: 'rgba(255,255,255,0.7)', lineHeight: 1.6 }}>
                  Empezar las pruebas no te obliga a donar. El equipo de trasplante se encarga de todas las decisiones médicas.
                </p>
                <div style={{ display: 'flex', flexDirection: 'column', gap: 12, marginTop: 20 }}>
                  <a className="btn btn-emerald" href={`mailto:${MATCH_EMAIL}`}>Preguntar por las pruebas →</a>
                  <Link className="btn btn-ghost" href="/es/hazte-donante">Únete a nuestra lista de donantes</Link>
                  <a className="btn btn-ghost" href={`https://www.facebook.com/sharer/sharer.php?u=${SHARE_URL}`} target="_blank" rel="noopener noreferrer">Comparte su historia</a>
                </div>
              </div>
            </div>
          </div>

          <p style={{ marginTop: 48, fontSize: 13, color: 'var(--muted)', lineHeight: 1.6 }}>
            Save One Person comparte historias y hace presentaciones. No damos consejos médicos: para preguntas médicas,
            habla con un centro de trasplantes. Nadie debería morir porque su historia no fue contada.
          </p>
        </div>
      </div>

      <style>{`
        @media (max-width: 900px) {
          .william-grid { grid-template-columns: 1fr !important; }
        }
      `}</style>
    </div>
  )
}
