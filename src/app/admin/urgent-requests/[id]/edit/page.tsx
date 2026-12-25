import { createClient } from '@/lib/supabase/server'
import { redirect, notFound } from 'next/navigation'
import AdminLayout from '@/components/admin/AdminLayout'
import UrgentRequestForm from '../../UrgentRequestForm'

interface Props {
  params: Promise<{ id: string }>
}

export default async function EditUrgentRequestPage({ params }: Props) {
  const { id } = await params
  const supabase = await createClient()
  const { data: { user } } = await supabase.auth.getUser()
  if (!user) redirect('/admin/login')

  const { data: req } = await supabase
    .from('urgent_requests')
    .select('*')
    .eq('id', id)
    .single()

  if (!req) notFound()

  return (
    <AdminLayout email={user.email}>
      <div className="admin-topbar">
        <h1 style={{ fontFamily: "'Fraunces', serif", fontSize: 22, color: 'var(--navy)' }}>Edit Request — {req.patient_name}</h1>
      </div>
      <div className="admin-content">
        {(req.submitter_email || req.contact_email || req.contact_phone) && (
          <div className="admin-card" style={{ marginBottom: 16 }} id="submitter-contact">
            <div style={{ fontWeight: 700, color: 'var(--navy)', marginBottom: 6 }}>Who sent this in</div>
            {req.relationship_to_patient && <div>Relationship: {req.relationship_to_patient}</div>}
            {req.submitter_email && <div>Submitted by: <a href={`mailto:${req.submitter_email}`}>{req.submitter_email}</a></div>}
            {req.contact_email && <div>Contact email: <a href={`mailto:${req.contact_email}`}>{req.contact_email}</a></div>}
            {req.contact_phone && <div>Contact phone: {req.contact_phone}</div>}
            {req.submission_status && <div>Submission status: {req.submission_status}</div>}
          </div>
        )}
        <div className="admin-card">
          <UrgentRequestForm initial={req} />
        </div>
      </div>
    </AdminLayout>
  )
}
