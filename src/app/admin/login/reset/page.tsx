'use client'

import { useEffect, useState } from 'react'
import { createClient } from '@/lib/supabase/client'
import { useRouter } from 'next/navigation'

// Landing page for the "Forgot password?" email link. The browser client
// picks up the one-time code in the link and signs the admin in, then this
// page lets them choose a new password.
export default function AdminResetPasswordPage() {
  const [ready, setReady] = useState(false)
  const [password, setPassword] = useState('')
  const [confirm, setConfirm] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [saving, setSaving] = useState(false)
  const router = useRouter()

  useEffect(() => {
    const supabase = createClient()
    const { data: sub } = supabase.auth.onAuthStateChange((event) => {
      if (event === 'PASSWORD_RECOVERY' || event === 'SIGNED_IN') {
        setError(null)
        setReady(true)
      }
    })
    supabase.auth.getSession().then(async ({ data }) => {
      if (data.session) return setReady(true)
      const code = new URLSearchParams(window.location.search).get('code')
      if (!code) return
      const { error } = await supabase.auth.exchangeCodeForSession(code)
      if (error) {
        // The client may already have used the code itself; only complain if no session came of it.
        const { data: again } = await supabase.auth.getSession()
        if (again.session) return setReady(true)
        setError('This link could not be used. Links work once, in the same browser where you clicked "Forgot password?". Go back to the sign-in page and request a new one.')
      } else {
        setReady(true)
      }
    })
    return () => sub.subscription.unsubscribe()
  }, [])

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    setError(null)
    if (password.length < 8) return setError('Use at least 8 characters.')
    if (password !== confirm) return setError('The two passwords do not match.')
    setSaving(true)
    const supabase = createClient()
    const { error } = await supabase.auth.updateUser({ password })
    if (error) {
      setError(error.message)
      setSaving(false)
      return
    }
    router.push('/admin')
    router.refresh()
  }

  return (
    <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'var(--grad-navy)', padding: 24 }}>
      <div style={{ width: '100%', maxWidth: 440, background: 'white', borderRadius: 'var(--r-3xl)', padding: 40, boxShadow: '0 24px 64px rgba(0,0,0,0.3)' }}>
        <h1 style={{ fontFamily: "'Fraunces', serif", fontSize: 24, color: 'var(--navy)', marginBottom: 8 }}>Set a new password</h1>
        {!ready && error ? (
          <p style={{ fontSize: 14, color: '#991b1b' }}>
            {error} <a href="/admin/login" style={{ color: 'var(--emerald)', fontWeight: 600 }}>Back to sign in</a>
          </p>
        ) : !ready ? (
          <p style={{ fontSize: 14, color: 'var(--muted)' }}>
            Checking your link… If nothing happens, open the newest &ldquo;reset password&rdquo; email again and click its link, or go back to the sign-in page and click &ldquo;Forgot password?&rdquo;.
          </p>
        ) : (
          <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: 16, marginTop: 16 }}>
            <label className="form-label" htmlFor="pw">New password</label>
            <input id="pw" className="form-input" type="password" required value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="new-password" />
            <label className="form-label" htmlFor="pw2">Type it again</label>
            <input id="pw2" className="form-input" type="password" required value={confirm} onChange={(e) => setConfirm(e.target.value)} autoComplete="new-password" />
            {error && (
              <div style={{ background: '#fee2e2', border: '1px solid #fca5a5', borderRadius: 'var(--r-xl)', padding: '12px 16px', fontSize: 14, color: '#991b1b' }}>{error}</div>
            )}
            <button type="submit" className="btn btn-emerald" disabled={saving} style={{ justifyContent: 'center', padding: '14px 24px', fontSize: 14 }}>
              {saving ? 'Saving…' : 'Save new password'}
            </button>
          </form>
        )}
      </div>
    </div>
  )
}
